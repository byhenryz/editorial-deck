---
name: editorial-deck
description: >-
  Build publication-grade, warm-editorial PowerPoint (.pptx) presentations and
  matched Matplotlib charts in Python (python-pptx + native OOXML transitions &
  Float-In animations) with zero AI-template clutter. Use when creating financial
  roadshows, investment or research decks, strategy pitches, academic defenses,
  or executive presentations that need magazine-grade typography, strong
  narrative structure, projection-ready contrast, and smooth PowerPoint/WPS/Keynote
  motion with safe back-navigation.
---

# Editorial Deck — Warm-Editorial Presentation System

Build high-taste, publication-grade `.pptx` decks in Python that look designed by an institutional research team or editorial studio — **never** like generic AI slide templates.

## Core Design Principles

1. **Warm Editorial Canvas, Zero AI Plastic**: Light warm-ivory canvas (`#FAF9F5`) + warm-oat section dividers (`#F0EEE6`) + crisp hairline rules (`#DFDDD4`). No dark title sandwiches, no default AI cold blues (`#1E3A5F`, `#6A9BCC`), no rounded boxes with thick colored bars, no drop shadows.
2. **Narrative Before Layout**: Always align on audience, story arc, and slide count before writing code. Keep main decks tight (12–16 slides) and move dense proofs, tables, or sensitivity curves into a standalone **Appendix Deck**.
3. **Charts Match the Deck**: Render Matplotlib charts at 300 DPI directly onto `#FAF9F5` with matching palette tokens, clear foreground/background hierarchy, direct end-labels, and zero text overlap.
4. **Silky Motion With Safe Back-Navigation**: Use subtle Cross-Fade / horizontal Push transitions and 460ms decelerated Float-In animations (`decel="100000"`) with `prevAc="skipTimed"` + `evt="onBegin"` so pressing Back (`←`) never traps the presenter in a slide-0 replay loop.
5. **Visual + XML Verification Gate**: Never deliver an uninspected `.pptx`. Always export to PDF → PNG via LibreOffice + `pdftoppm`, visually inspect every slide, and run `scripts/validate_pptx.py`.

---

## 5-Phase Workflow

### Phase 1 — Outline & Narrative Lock (Before Coding)
Read [references/narrative-patterns.md](./references/narrative-patterns.md) when planning a new deck.
- Confirm: **audience**, **goal**, **slide budget** (default 12–16 main slides + optional separate appendix), **language**, and **speaker split** (if multi-speaker, align handoff on a section divider).
- Choose a narrative archetype matching the topic (Research/Finance Roadshow, Strategy/Product Pitch, Academic/Tech Talk, or Executive Review) — never force a fixed template onto an unrelated subject.
- Draft a 1-line **action headline** (conclusion or sharp question) + **layout choice** per slide. Get user sign-off on the outline before generating code.

### Phase 2 — Unified Data Charts (If Data-Driven)
Read [references/chart-guidelines.md](./references/chart-guidelines.md) and reuse [scripts/chart_theme.py](./scripts/chart_theme.py).
- Apply `apply_editorial_chart_style(theme=...)` so every chart shares the exact canvas (`#FAF9F5`) and semantic colors of the deck.
- Enforce foreground/background hierarchy (highlight 1–3 primary series; demote baselines to thin warm-gray dashed/dotted lines).
- Put legends outside the data region (`bbox_to_anchor`) or reserve generous `ylim` headroom; inspect generated chart PNGs before embedding.

### Phase 3 — Slide Construction (Python-PPTX)
Read [references/design-system.md](./references/design-system.md) and [references/layout-catalog.md](./references/layout-catalog.md).
Import reusable primitives from [scripts/editorial_kit.py](./scripts/editorial_kit.py):
- `EditorialDeck(theme="terracotta", animation_mode="float_in")` — manages 16:9 widescreen setup, color theme, bilingual Sans+Serif font binding (`a:ea` / `a:cs`), shadow stripping, and transitions.
- Layout helpers: `add_cover_slide`, `add_section_slide`, `add_header`, `add_stat_item`, `add_editorial_note`, `add_callout_box`, `add_editorial_table`, `add_pic_fit`, `add_closing_slide`.
- Write concise, human prose: strip AI clichés ("not X, but Y", forced triads, vague slogans, `Source:` footer clutter) and proactively state honest boundaries/tradeoffs.

### Phase 4 — Smooth OOXML Transitions & Animations
Use `deck.attach_builds(slide, steps, auto_first=True)` from [scripts/editorial_kit.py](./scripts/editorial_kit.py):
- **Transitions**: `fade` (`thruBlk="0"`, `spd="fast"`) on content slides; `push` (`dir="r"`, `spd="med"`) on section dividers and closing slide.
- **In-slide motion**: First visual group floats in automatically on slide open (`evt="onBegin"` + `withEffect`); subsequent takeaway groups advance cleanly on click (`clickEffect`). Tables automatically use pure fade (`presetID="10"`) to avoid PowerPoint/WPS `<p:graphicFrame>` jitter.
- **Back-navigation safety**: `<p:seq>` always includes `prevAc="skipTimed"`, and auto-entry containers always include `<p:cond delay="indefinite"/>` alongside `<p:cond evt="onBegin" delay="0"><p:tn val="mainSeqId"/></p:cond>`. Never emit bare `<p:cond delay="0"/>` on `mainSeq` children.
- If the presenter wants **1-press instant Back on every slide with zero click stops**, set `animation_mode="transitions_only"`.

### Phase 5 — Mandatory Visual & OOXML QA Gate
1. Export PDF and slide PNGs using `export_pdf_and_pngs(...)` in [scripts/editorial_kit.py](./scripts/editorial_kit.py) (uses isolated LibreOffice profile `HOME=/tmp soffice -env:UserInstallation=file:///tmp/lo_editorial_deck --headless --convert-to pdf` + `pdftoppm -png -r 150`).
2. Run the automated integrity checker:
   ```bash
   python scripts/validate_pptx.py path/to/output.pptx
   ```
   Confirm exit code `0`: zero missing `spid` targets, zero duplicate `cTn` IDs, valid `<p:transition>` on every slide, `prevAc="skipTimed"`, and zero unconditional `delay="0"` traps.
3. Visually inspect **every rendered slide PNG** (`slide-01.png` ... `slide-NN.png`). Fix any text clipping, orphan character wrapping, legend/curve collisions, or footer crowding, then re-render and re-verify modified slides.

---

## Reference Map

| File | When to Read |
|---|---|
| [references/design-system.md](./references/design-system.md) | Choosing a warm theme preset, font pairing, contrast rules, or checking anti-AI-slop guardrails |
| [references/narrative-patterns.md](./references/narrative-patterns.md) | Structuring the deck outline for Finance/Research, Strategy/Pitch, Academic, or Review talks |
| [references/layout-catalog.md](./references/layout-catalog.md) | Selecting from 8 editorial 16:9 slide archetypes and exact inch coordinates |
| [references/chart-guidelines.md](./references/chart-guidelines.md) | Designing projection-ready Matplotlib charts that match the slide canvas |
| [scripts/editorial_kit.py](./scripts/editorial_kit.py) | Reusable Python-PPTX layout primitives, shadow stripper, OOXML motion engine & PDF/PNG exporter |
| [scripts/chart_theme.py](./scripts/chart_theme.py) | Reusable Matplotlib warm-editorial theme & annotation helpers |
| [scripts/validate_pptx.py](./scripts/validate_pptx.py) | Automated OOXML animation, transition, and back-navigation validator |
| [examples/demo_deck.py](./examples/demo_deck.py) | Minimal runnable 6-slide showcase demonstrating the full pipeline |
