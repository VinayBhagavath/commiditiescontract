import re


def chunk_by_sections(text: str, max_chunk_size: int = 4000) -> list[dict]:
    """Split contract text into sections based on headings."""
    patterns = [
        r"(?:^|\n)\s*(ARTICLE\s+[IVXLC\d]+[\.\:]?[^\n]*)",
        r"(?:^|\n)\s*(Section\s+\d+[\.\d]*[\.\:]?[^\n]*)",
        r"(?:^|\n)\s*(SECTION\s+\d+[\.\d]*[\.\:]?[^\n]*)",
        r"(?:^|\n)\s*(\d+\.\d+[\.\d]*\s+[A-Z][^\n]*)",
        r"(?:^|\n)\s*(§\s*\d+[^\n]*)",
    ]
    combined_pattern = "|".join(f"({p})" for p in patterns)

    matches = list(re.finditer(combined_pattern, text, re.MULTILINE | re.IGNORECASE))

    if not matches:
        return [
            {"text": text[i : i + max_chunk_size], "section": f"Chunk {i // max_chunk_size + 1}"}
            for i in range(0, len(text), max_chunk_size)
        ]

    chunks: list[dict] = []
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        section_text = text[start:end].strip()
        section_heading = (match.group(0) or "Section").strip()[:200]

        if len(section_text) > max_chunk_size:
            for j in range(0, len(section_text), max_chunk_size):
                part = section_text[j : j + max_chunk_size]
                chunks.append(
                    {
                        "text": part,
                        "section": f"{section_heading} (part {j // max_chunk_size + 1})",
                    }
                )
        else:
            chunks.append({"text": section_text, "section": section_heading})

    return chunks or [{"text": text[:max_chunk_size], "section": "Full document"}]
