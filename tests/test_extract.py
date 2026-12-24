import pymupdf

from extralit_ocr.extract import extract_markdown_with_hierarchy


def test_extracts_headings_and_body_without_running_headers():
    doc = pymupdf.open()
    for title in ("Insect Biomass Study", "Second Page Results"):
        page = doc.new_page()
        page.insert_text((72, 30), "Journal of Examples", fontsize=8)
        page.insert_text((72, 100), title, fontsize=20, fontname="hebo")
        page.insert_textbox((72, 130, 520, 300), "Traps were placed in protected areas. " * 12, fontsize=11)
        page.insert_text((72, 330), "Methods", fontsize=15, fontname="hebo")
        page.insert_textbox((72, 350, 520, 520), "Samples were weighed every week. " * 12, fontsize=11)

    markdown, metadata = extract_markdown_with_hierarchy(doc.tobytes(), "sample.pdf")

    assert "# **Insect Biomass Study**" in markdown.splitlines()[0]
    assert "## **Methods**" in markdown
    assert markdown.count("Traps were placed") == 24
    assert "Journal of Examples" not in markdown
    assert metadata == {
        "pages": 2,
        "toc_entries": 0,
        "headers_strategy": "layout",
        "header_levels_detected": 2,
        "margins": {"left": 0, "top": 0, "right": 0, "bottom": 0},
        "output_path": None,
        "output_size_chars": len(markdown),
    }
