from __future__ import annotations

import csv
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

DOCX = Path("buku.docx")
OUT_DIR = Path("build/docx-analysis")
FIG_DIR = Path("figures/docx")

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def qn(ns: str, name: str) -> str:
    return f"{{{NS[ns]}}}{name}"


def get_attr(el: ET.Element, ns: str, name: str) -> str | None:
    return el.attrib.get(qn(ns, name))


def load_xml(name: str) -> ET.Element:
    with zipfile.ZipFile(DOCX) as zf:
        return ET.fromstring(zf.read(name))


def load_relationships() -> dict[str, str]:
    root = load_xml("word/_rels/document.xml.rels")
    rels: dict[str, str] = {}
    for rel in root.findall("rel:Relationship", NS):
        rel_id = rel.attrib.get("Id")
        target = rel.attrib.get("Target")
        if rel_id and target:
            rels[rel_id] = target
    return rels


def text_from(el: ET.Element) -> str:
    pieces: list[str] = []
    for child in el.iter():
        tag = child.tag
        if tag == qn("w", "t"):
            pieces.append(child.text or "")
        elif tag == qn("w", "tab"):
            pieces.append("\t")
        elif tag == qn("w", "br"):
            pieces.append("\n")
    return "".join(pieces)


def paragraph_style(p: ET.Element) -> str:
    pstyle = p.find("w:pPr/w:pStyle", NS)
    return get_attr(pstyle, "w", "val") if pstyle is not None else ""


def paragraph_images(p: ET.Element, rels: dict[str, str]) -> list[str]:
    images: list[str] = []
    for blip in p.findall(".//a:blip", NS):
        rel_id = get_attr(blip, "r", "embed") or get_attr(blip, "r", "link")
        if rel_id:
            target = rels.get(rel_id, rel_id)
            images.append(Path(target).name)
    return images


def table_rows(tbl: ET.Element) -> list[list[str]]:
    rows: list[list[str]] = []
    for tr in tbl.findall("w:tr", NS):
        row: list[str] = []
        for tc in tr.findall("w:tc", NS):
            cell_parts: list[str] = []
            for p in tc.findall("w:p", NS):
                txt = normalize_space(text_from(p))
                if txt:
                    cell_parts.append(txt)
            row.append(" ".join(cell_parts))
        rows.append(row)
    return rows


def normalize_space(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def image_number(name: str) -> int:
    match = re.search(r"(\d+)", name)
    return int(match.group(1)) if match else 0


def write_image_inventory() -> None:
    rows = []
    for path in sorted(FIG_DIR.glob("*"), key=lambda p: image_number(p.name)):
        rows.append(
            {
                "file": path.name,
                "bytes": path.stat().st_size,
                "mapped_caption": "",
                "mapped_chapter": "",
                "status": "extracted",
            }
        )
    with (OUT_DIR / "image-map.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["file", "bytes", "mapped_caption", "mapped_chapter", "status"],
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rels = load_relationships()
    root = load_xml("word/document.xml")
    body = root.find("w:body", NS)
    if body is None:
        raise RuntimeError("word/document.xml has no body")

    records: list[dict[str, str]] = []
    image_context: list[dict[str, str]] = []
    pending_images: list[str] = []
    last_heading = ""

    for idx, child in enumerate(list(body), start=1):
        if child.tag == qn("w", "p"):
            style = paragraph_style(child)
            text = normalize_space(text_from(child))
            images = paragraph_images(child, rels)
            if text.startswith(("BAB ", "1.", "2.", "3.", "4.", "5.")):
                last_heading = text
            if images:
                pending_images.extend(images)
            if text or images:
                records.append(
                    {
                        "index": str(idx),
                        "type": "paragraph",
                        "style": style,
                        "text": text,
                        "images": ";".join(images),
                    }
                )
            if text.startswith("Gambar ") and pending_images:
                for image_name in pending_images:
                    image_context.append(
                        {
                            "image": image_name,
                            "caption": text,
                            "near_heading": last_heading,
                            "body_index": str(idx),
                        }
                    )
                pending_images = []
        elif child.tag == qn("w", "tbl"):
            rows = table_rows(child)
            preview = " | ".join(" ; ".join(row) for row in rows[:3])
            records.append(
                {
                    "index": str(idx),
                    "type": "table",
                    "style": "",
                    "text": preview,
                    "images": "",
                }
            )

    with (OUT_DIR / "document-structure.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["index", "type", "style", "text", "images"])
        writer.writeheader()
        writer.writerows(records)

    with (OUT_DIR / "image-context.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["image", "caption", "near_heading", "body_index"])
        writer.writeheader()
        writer.writerows(image_context)

    with (OUT_DIR / "document-structure.txt").open("w", encoding="utf-8") as f:
        for record in records:
            images = f" [images={record['images']}]" if record["images"] else ""
            f.write(
                f"{record['index']:>4} {record['type']:<9} {record['style']:<20} "
                f"{record['text']}{images}\n"
            )

    write_image_inventory()


if __name__ == "__main__":
    main()
