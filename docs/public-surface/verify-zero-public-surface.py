"""Offline checks for Zero's public Pages artifact (not a native runtime test)."""
from __future__ import annotations

import hashlib
import re
from html.parser import HTMLParser
from pathlib import Path

PHASES = [f"phase-{n}" for n in range(1, 9)]
HOST_REVISIONS = {
    "zero-entropy-lab": "169a86fc5dbed9a2839f2232318102e8f50a4f5b",
    "welcome-to-github": "5043361bda4c964bcd5c66a1a1f21d7c508afa0c",
}
PHASE_RANGES = [(111, 118), (119, 120), (121, 124), (125, 134), (125, 134), (135, 139), (135, 139), (140, 209)]
# These are the retained snapshot and normalized historical exhibit text/link
# projection observed at the 2027-01-01 presentation baseline. Change either
# only with an explicit historical correction and accompanying provenance.
ARCHIVE_SHA256 = "76cd6b0301b6680e581fcc00ee8f230a14f69e363feb8513526606ef183a8e39"
HISTORICAL_PROJECTION_SHA256 = "4fd0d448247c32cbaa216d1611ac27f5b222b4e15812c93765bdea96800528c4"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


class ReadingPage(HTMLParser):
    """Collect only the source-reading attributes, links, and bilingual labels."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[str] = []
        self.explorers: list[dict] = []
        self.controls: list[dict] = []
        self.choices: list[dict] = []
        self.marks: list[dict] = []
        self.panels: list[dict] = []
        self.choice_languages: dict[str, set[str]] = {}
        self.panel_languages: dict[str, set[str]] = {}
        self.panel_links: dict[str, list[str]] = {}
        self.choice: str | None = None
        self.panel: str | None = None

    def handle_starttag(self, tag: str, attributes: list[tuple[str, str | None]]) -> None:
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.append(attrs["id"] or "")
        if tag == "a":
            href = attrs.get("href", "") or ""
            self.links.append(href)
            if self.panel is not None:
                self.panel_links[self.panel].append(href)
        if "data-stage-explorer" in attrs:
            self.explorers.append(attrs)
        if "data-stage-controls" in attrs:
            self.controls.append(attrs)
        if "data-stage-pick" in attrs:
            require(tag == "button", "A phase choice must be a native button")
            self.choices.append(attrs)
            self.choice = attrs["data-stage-pick"]
            self.choice_languages[self.choice] = set()
        if "data-stage-mark" in attrs:
            require(tag == "g", "Each phase mark must remain an SVG group")
            self.marks.append(attrs)
        if "data-stage-panel" in attrs:
            require(tag == "article", "A phase panel must remain an article")
            self.panels.append(attrs)
            self.panel = attrs["id"]
            self.panel_languages[self.panel] = set()
            self.panel_links[self.panel] = []
        if tag == "span":
            langs = set((attrs.get("class", "") or "").split()) & {"zh", "en"}
            if self.choice is not None:
                self.choice_languages[self.choice].update(langs)
            if self.panel is not None:
                self.panel_languages[self.panel].update(langs)

    def handle_endtag(self, tag: str) -> None:
        if tag == "button":
            self.choice = None
        if tag == "article":
            self.panel = None


class HistoricProjection(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.text: list[str] = []
        self.links: list[str] = []

    def handle_data(self, data: str) -> None:
        self.text.append(data)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            self.links.append(dict(attrs).get("href", "") or "")


def source_url(host: str, line_range: tuple[int, int]) -> str:
    first, last = line_range
    return f"https://github.com/lostlight530/{host}/blob/{HOST_REVISIONS[host]}/.github/workflows/nexus-life-cycle.yml#L{first}-L{last}"


def verify_inputs(html: str, readme: str, public_guide: str, archived_html: bytes) -> dict:
    page = ReadingPage()
    page.feed(html)
    require(len(page.ids) == len(set(page.ids)), "Duplicate public-page IDs")
    for href in page.links:
        if href.startswith("#") and len(href) > 1:
            require(href[1:] in page.ids, f"Missing public-page anchor: {href}")
    require("。" not in html, "Visible current bilingual surface contains U+3002")

    require(len(page.explorers) == 1 and len(page.controls) == 1, "One source-reading explorer and control group required")
    require("hidden" in page.controls[0] and page.controls[0].get("role") == "group", "Controls must be hidden before enhancement")
    require([a["data-stage-pick"] for a in page.choices] == PHASES, "Phase controls must match eight ordered phases")
    require([a["id"] for a in page.panels] == PHASES, "Reading panels must match eight ordered phases")
    for index, (button, panel) in enumerate(zip(page.choices, page.panels)):
        phase = PHASES[index]
        require(button.get("type") == "button" and button.get("aria-controls") == phase, f"Incorrect native choice target: {phase}")
        require(button.get("aria-pressed") == str(index == 0).lower(), f"Wrong initial selection: {phase}")
        require("hidden" not in panel, f"{phase} must be visible with JavaScript disabled")
        require(page.choice_languages[phase] == {"zh", "en"}, f"Missing bilingual control label: {phase}")
        require(page.panel_languages[phase] == {"zh", "en"}, f"Missing bilingual reading content: {phase}")
        require(page.panel_links[phase] == [source_url(host, PHASE_RANGES[index]) for host in HOST_REVISIONS],
                f"Wrong or unpinned two-host workflow source: {phase}")

    lanes: dict[str, list[str]] = {"zero": [], "welcome": []}
    for mark in page.marks:
        classes = set((mark.get("class", "") or "").split())
        lane = classes & set(lanes)
        require(len(lane) == 1, "Each graphical mark must belong to exactly one independent lane")
        lanes[next(iter(lane))].append(mark["data-stage-mark"])
    require(all(sequence == PHASES for sequence in lanes.values()), "Both graphical lanes must independently represent the eight phases")

    # Static source wiring checks complement the HTML contract. These do not
    # execute JavaScript, calculate visual layout or claim browser acceptance.
    inline = html[html.index("<script>"):html.index("</script>")]
    compact = re.sub(r"\s+", "", inline)
    for marker in (
        "document.querySelectorAll('[data-stage-explorer]')",
        "root.querySelectorAll('[data-stage-pick]')",
        "root.querySelectorAll('[data-stage-mark]')",
        "root.querySelectorAll('[data-stage-panel]')",
        "p.addEventListener('click',function(){select(p.getAttribute('data-stage-pick'))})",
        "m.addEventListener('click',function(){select(m.getAttribute('data-stage-mark'))})",
        "p.setAttribute('aria-pressed',String(p.getAttribute('data-stage-pick')===id))",
        "m.toggleAttribute('data-active',m.getAttribute('data-stage-mark')===id)",
        "panel.hidden=panel.id!==id",
        "select(picks[0].getAttribute('data-stage-pick'));controls.hidden=false",
    ):
        require(marker in compact, f"Selection handler contract not found: {marker}")

    for document in (readme, public_guide):
        require("#flow" in document and "JavaScript" in document, "Document the source-reading route and fallback")
    require("固定 YAML" in readme and "revision-pinned YAML" in public_guide,
            "Root and public-surface documentation must identify pinned source references")

    require(hashlib.sha256(archived_html).hexdigest() == ARCHIVE_SHA256,
            "Retained pre-redesign HTML snapshot changed")
    historical = HistoricProjection()
    start = html.index('<section class="wf-history-marker" id="history">')
    end = html.index("<script>", start)
    historical.feed(html[start:end])
    normalized = re.sub(r"\s+", " ", " ".join(historical.text)).strip()
    projection = (normalized + "\0" + "\n".join(historical.links)).encode()
    require(hashlib.sha256(projection).hexdigest() == HISTORICAL_PROJECTION_SHA256,
            "Historical exhibit text or reference links changed")
    return {"phases": len(PHASES), "lane_marks": len(page.marks), "pinned_source_links": 2 * len(PHASES),
            "bilingual_panels": len(page.panels), "initial_visible_panels": len(page.panels),
            "history": "ARCHIVE_BYTES_AND_TEXT_LINKS_MATCH", "browser": "NOT_EXECUTED"}


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    result = verify_inputs(
        (root / "index.html").read_text(encoding="utf-8"),
        (root / "README.md").read_text(encoding="utf-8"),
        (root / "docs/public-surface/README.md").read_text(encoding="utf-8"),
        (root / "docs/public-surface/2026-11-13-pre-workflow-first-index.html").read_bytes(),
    )
    print("ZERO_PUBLIC_SURFACE_PASS", result)


if __name__ == "__main__":
    main()
