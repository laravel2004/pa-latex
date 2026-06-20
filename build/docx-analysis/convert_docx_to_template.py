from __future__ import annotations

import re
import unicodedata
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET

DOCX = Path("buku.docx")
OUT_DIR = Path("build/docx-analysis")
FIG_DIR = Path("figures/docx")

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

CHAPTER_FILES = {
    "I": "chapters/bab1.tex",
    "II": "chapters/bab2.tex",
    "III": "chapters/bab3.tex",
    "IV": "chapters/bab4.tex",
    "V": "chapters/bab5.tex",
}

ROMAN_TO_INT = {
    "I": 1,
    "II": 2,
    "III": 3,
    "IV": 4,
    "V": 5,
}

REFERENCE_TEXTS = [
    "Rantung, V. P., and ST, M. (2023). Teknik-Teknik Pemrosesan Bahasa Alami (NLP). Lakeisha.",
    "Amien, M. (2023). Sejarah dan perkembangan teknik Natural Language Processing (NLP) bahasa Indonesia: Tinjauan tentang sejarah, perkembangan teknologi, dan aplikasi NLP dalam bahasa Indonesia. arXiv preprint arXiv:2304.02746.",
    "Patil, N., Patil, A., and Pawar, B. V. (2020). Named Entity Recognition using Conditional Random Fields. Procedia Computer Science.",
    "Arianto, D. B. (2023). Pengembangan Model Named Entity Recognition Untuk Pengenalan Entitas Pada Data Obat Indonesia.",
    "Ramshaw, L. A., and Marcus, M. P. (1995). Text Chunking using Transformation-Based Learning (arXiv:cmp-lg/9505040).",
    "Abdillah, A. F., Purwitasari, D., Junita, S., and Purnomo, M. H. (2023). Pengenalan Entitas Biomedis dalam Teks Konsultasi Kesehatan Online Berbahasa Indonesia Berbasis Arsitektur Transformers. Jurnal Teknologi Informasi dan Ilmu Komputer (JTIIK), 10, 131-140.",
    "Wilyani, F., Arif, Q. N., and Aslimar, F. (2024). Pengenalan Dasar Pemrograman Python Dengan Google Colaboratory. Jurnal Pelayanan dan Pengabdian Masyarakat Indonesia, 3(1), 08-14.",
    "Arasy, J. M., Prasasti, A. L., and Novianty, A. (2024). Pengembangan Backend untuk Efisiensi Pengelolaan dan Penyebaran Informasi di Himpunan Mahasiswa Teknik Komputer. Jurnal Nasional SAINS dan TEKNIK, 2(2), 35-42. https://doi.org/10.25124/jnst.v2i2.8745.",
    "Fau, A. (2024). Pelatihan Pengenalan Dasar Framework Flutter dalam Pembangunan Aplikasi Mobile. BERBAKTI: Jurnal Pengabdian Kepada Masyarakat, 1(01), 23-28.",
    "Ramdoni, M. M., and Herdiansyah, M. I. (2023). Pengembangan Sistem Informasi Konsultasi Dokter Menggunakan Framework Laravel. Journal of Information System Research (JOSH), 4(3), 831-839.",
    "Anggraini, M. T., and Rohmani, A. (2012). Hubungan kepuasan pasien dengan minat pasien dalam pemanfaatan ulang pelayanan kesehatan pada praktek dokter keluarga. In Prosiding Seminar Nasional dan Internasional (Vol. 1, No. 1).",
    "Purwitasari, D., Abdillah, A. F., Juanita, S., Purnama, I., and Purnomo, M. H. (2023). A Comparison of Transformer and BiLSTM Based BioNER Model with Self-Training on Low-Resource Language Texts of Online Health Consultations. International Journal of Intelligent Engineering and Systems, 16(6).",
    "Mitrofan, M., and Pais, V. (2022). Improving Romanian BioNER using a biologically inspired system. In Proceedings of the 21st Workshop on Biomedical Language Processing, 316-322.",
    "Conneau, A., Khandelwal, K., Goyal, N., Chaudhary, V., Wenzek, G., Guzman, F., Grave, E., Ott, M., Zettlemoyer, L., and Stoyanov, V. (2020). Unsupervised Cross-lingual Representation Learning at Scale. Proceedings of ACL, 8440-8451. https://doi.org/10.18653/v1/2020.acl-main.747.",
    "Mehta, R., and Varma, V. (2023). LLM-RM at SemEval-2023 Task 2: Multilingual Complex NER using XLM-RoBERTa. In Proceedings of the 17th International Workshop on Semantic Evaluation, 453-456. https://aclanthology.org/2023.semeval-1.62.pdf.",
    "Mabotha, E., Mabunda, N. E., Ali, A., and Khan, B. (2025). Exploring dynamic RESTful API implementation in IoT environments using Docker. Scientific Reports, 15, 34267.",
    "Bednarz, B., and Milosz, M. (2025). Benchmarking the performance of Python web frameworks. Journal of Computer Sciences Institute, 36, 336-341. https://doi.org/10.35784/jcsi.7738.",
    "Safitri, A. N., and Harkespan, I. (2024). Pengembangan web service menggunakan framework FastAPI untuk meningkatkan kemudahan integrasi sistem informasi akademik multiplatform. Jurnal Teknoif Teknik Informatika Institut Teknologi Padang, 12(2), 149-157. https://doi.org/10.21063/jtif.2024.V12.2.149-157.",
]


@dataclass
class Record:
    kind: str
    text: str = ""
    style: str = ""
    images: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)


def qn(ns: str, name: str) -> str:
    return f"{{{NS[ns]}}}{name}"


def attr(el: ET.Element | None, ns: str, name: str) -> str | None:
    return el.attrib.get(qn(ns, name)) if el is not None else None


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


def normalize_text(text: str) -> str:
    replacements = {
        "\xa0": " ",
        "\r": "\n",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\uf0b7": "",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def text_from(el: ET.Element) -> str:
    pieces: list[str] = []
    for child in el.iter():
        if child.tag == qn("w", "t"):
            pieces.append(child.text or "")
        elif child.tag == qn("w", "tab"):
            pieces.append(" ")
        elif child.tag == qn("w", "br"):
            pieces.append("\n")
    return normalize_text("".join(pieces))


def paragraph_style(p: ET.Element) -> str:
    return attr(p.find("w:pPr/w:pStyle", NS), "w", "val") or ""


def paragraph_images(p: ET.Element, rels: dict[str, str]) -> list[str]:
    images: list[str] = []
    for blip in p.findall(".//a:blip", NS):
        rel_id = attr(blip, "r", "embed") or attr(blip, "r", "link")
        if rel_id:
            target = rels.get(rel_id, rel_id)
            images.append(Path(target).name)
    return images


def table_rows(tbl: ET.Element) -> list[list[str]]:
    rows: list[list[str]] = []
    for tr in tbl.findall("w:tr", NS):
        row: list[str] = []
        for tc in tr.findall("w:tc", NS):
            cell_parts = [text_from(p) for p in tc.findall("w:p", NS)]
            row.append(" ".join(part for part in cell_parts if part))
        if any(cell.strip() for cell in row):
            rows.append(row)
    return rows


def load_records() -> list[Record]:
    rels = load_relationships()
    root = load_xml("word/document.xml")
    body = root.find("w:body", NS)
    if body is None:
        raise RuntimeError("word/document.xml has no body")

    records: list[Record] = []
    for child in list(body):
        if child.tag == qn("w", "p"):
            text = text_from(child)
            images = paragraph_images(child, rels)
            style = paragraph_style(child)
            if text or images:
                records.append(Record("paragraph", text=text, style=style, images=images))
        elif child.tag == qn("w", "tbl"):
            records.append(Record("table", rows=table_rows(child)))
    return records


def latex_escape_plain(text: str) -> str:
    text = normalize_text(text)
    text = text.replace("\\", r"\textbackslash{}")
    replacements = {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "→": r"$\rightarrow$",
        "≤": r"$\leq$",
        "≥": r"$\geq$",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    return text


def latex_text(text: str) -> str:
    text = normalize_text(text)
    pattern = re.compile(r"(?:\[(\d+)\])+")
    parts: list[str] = []
    pos = 0
    for match in pattern.finditer(text):
        parts.append(latex_escape_plain(text[pos : match.start()]))
        nums = re.findall(r"\[(\d+)\]", match.group(0))
        keys = ",".join(f"ref{num}" for num in nums)
        parts.append(rf"\cite{{{keys}}}")
        pos = match.end()
    parts.append(latex_escape_plain(text[pos:]))
    return "".join(parts)


def strip_heading_number(text: str) -> str:
    return re.sub(r"^\d+(?:\.\d+)*\s+", "", text).strip()


def strip_caption_number(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^Gambar\s+\d+(?:\.\d+)*\s+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^Tabel\s+\d+(?:\.\d+)*\s+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^\d+(?:\.\d+)*\s+", "", text)
    return text.strip()


def slugify(text: str, prefix: str) -> str:
    text = strip_caption_number(text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    if not text:
        text = "item"
    return f"{prefix}:{text[:60].strip('-')}"


def is_chapter_marker(text: str) -> str | None:
    match = re.fullmatch(r"BAB\s+([IVX]+)", text.strip(), flags=re.IGNORECASE)
    if not match:
        return None
    roman = match.group(1).upper()
    return roman if roman in CHAPTER_FILES else None


def is_caption_text(text: str) -> bool:
    text = text.strip()
    return bool(
        re.match(r"^Gambar\s+\d+(?:\.\d+)*\s+", text, flags=re.IGNORECASE)
        or re.match(r"^\d+\.\d+\s+[A-Z].+", text)
    )


def is_table_caption(text: str) -> bool:
    return bool(re.match(r"^Tabel\s+\d+(?:\.\d+)*\s+", text.strip(), flags=re.IGNORECASE))


def figure_block(images: list[str], caption: str, used_labels: set[str]) -> str:
    caption_clean = strip_caption_number(caption)
    label_base = slugify(caption_clean, "fig")
    blocks: list[str] = []
    for idx, image in enumerate(images, start=1):
        label = label_base
        if len(images) > 1:
            label = f"{label}-{idx}"
        unique = label
        suffix = 2
        while unique in used_labels:
            unique = f"{label}-{suffix}"
            suffix += 1
        used_labels.add(unique)
        caption_part = caption_clean if idx == 1 else f"{caption_clean} ({idx})"
        blocks.append(
            "\n".join(
                [
                    r"\begin{figure}[H]",
                    r"  \centering",
                    rf"  \includegraphics[width=0.85\textwidth,height=0.70\textheight,keepaspectratio]{{figures/docx/{image}}}",
                    rf"  \caption{{{latex_text(caption_part)}}}",
                    rf"  \label{{{unique}}}",
                    r"\end{figure}",
                ]
            )
        )
    return "\n\n".join(blocks)


def table_block(rows: list[list[str]], caption: str, used_labels: set[str]) -> str:
    caption_clean = strip_caption_number(caption)
    label = slugify(caption_clean, "tab")
    unique = label
    suffix = 2
    while unique in used_labels:
        unique = f"{label}-{suffix}"
        suffix += 1
    used_labels.add(unique)
    col_count = max((len(row) for row in rows), default=1)
    colspec = " ".join(["X"] * col_count)
    body_lines: list[str] = []
    for row in rows:
        padded = row + [""] * (col_count - len(row))
        cells = [latex_text(cell) for cell in padded]
        body_lines.append("    " + " & ".join(cells) + r" \\")
    return "\n".join(
        [
            rf"\begin{{longtblr}}[caption={{{latex_text(caption_clean)}}}, label={{{unique}}}]{{colspec={{{colspec}}}, width=\textwidth}}",
            *body_lines,
            r"\end{longtblr}",
        ]
    )


def plain_paragraph(text: str) -> str:
    return latex_text(text)


def records_by_chapter(records: list[Record]) -> dict[str, tuple[str, list[Record]]]:
    chapters: dict[str, tuple[str, list[Record]]] = {}
    i = 0
    current_roman: str | None = None
    current_title = ""
    current_records: list[Record] = []
    while i < len(records):
        rec = records[i]
        roman = is_chapter_marker(rec.text) if rec.kind == "paragraph" else None
        if roman:
            if current_roman:
                chapters[current_roman] = (current_title, current_records)
            current_roman = roman
            current_title = ""
            current_records = []
            if i + 1 < len(records) and records[i + 1].kind == "paragraph":
                current_title = records[i + 1].text.strip()
                i += 2
                continue
        elif current_roman:
            if rec.text == "(Halaman ini sengaja dikosongkan)":
                i += 1
                continue
            if rec.text == "DAFTAR PUSTAKA":
                chapters[current_roman] = (current_title, current_records)
                break
            current_records.append(rec)
        i += 1
    return chapters


def convert_chapter(roman: str, title: str, records: list[Record]) -> str:
    used_labels: set[str] = set()
    lines: list[str] = [
        "%============================================================",
        f"% BAB {ROMAN_TO_INT[roman]} -- hasil migrasi otomatis dari buku.docx",
        "%============================================================",
        rf"\chapter{{{latex_text(title)}}}",
        "",
    ]
    pending_table_caption = ""
    i = 0
    while i < len(records):
        rec = records[i]
        if rec.kind == "table":
            caption = pending_table_caption or f"Tabel Bab {ROMAN_TO_INT[roman]}"
            lines.append(table_block(rec.rows, caption, used_labels))
            lines.append("")
            pending_table_caption = ""
            i += 1
            continue

        text = rec.text.strip()
        if not text and not rec.images:
            i += 1
            continue
        if text == title:
            i += 1
            continue

        if rec.style == "Heading2":
            lines.append(rf"\section{{{latex_text(strip_heading_number(text))}}}")
            lines.append("")
            if rec.images and i + 1 < len(records) and is_caption_text(records[i + 1].text):
                lines.append(figure_block(rec.images, records[i + 1].text, used_labels))
                lines.append("")
                i += 2
            else:
                i += 1
            continue

        if rec.style == "Heading3":
            lines.append(rf"\subsection{{{latex_text(strip_heading_number(text))}}}")
            lines.append("")
            if rec.images and i + 1 < len(records) and is_caption_text(records[i + 1].text):
                lines.append(figure_block(rec.images, records[i + 1].text, used_labels))
                lines.append("")
                i += 2
            else:
                i += 1
            continue

        if is_table_caption(text):
            pending_table_caption = text
            i += 1
            continue

        if rec.images:
            if is_caption_text(text):
                lines.append(figure_block(rec.images, text, used_labels))
                lines.append("")
            elif i + 1 < len(records) and is_caption_text(records[i + 1].text):
                if text:
                    lines.append(plain_paragraph(text))
                    lines.append("")
                lines.append(figure_block(rec.images, records[i + 1].text, used_labels))
                lines.append("")
                i += 2
                continue
            else:
                if text:
                    lines.append(plain_paragraph(text))
                    lines.append("")
                lines.append(figure_block(rec.images, f"Ilustrasi {ROMAN_TO_INT[roman]}", used_labels))
                lines.append("")
            i += 1
            continue

        if text:
            lines.append(plain_paragraph(text))
            lines.append("")
        i += 1

    return "\n".join(lines).rstrip() + "\n"


def write_references() -> None:
    entries: list[str] = []
    for idx, ref in enumerate(REFERENCE_TEXTS, start=1):
        entries.append(
            "\n".join(
                [
                    rf"@misc{{ref{idx},",
                    rf"  note = {{{latex_escape_plain(ref)}}}",
                    "}",
                ]
            )
        )
    Path("references.bib").write_text("\n\n".join(entries) + "\n", encoding="utf-8")


def main() -> None:
    records = load_records()
    chapters = records_by_chapter(records)
    for roman, path in CHAPTER_FILES.items():
        title, recs = chapters[roman]
        Path(path).write_text(convert_chapter(roman, title, recs), encoding="utf-8")
    write_references()


if __name__ == "__main__":
    main()
