# Editorial Deck

**Warm-Editorial Presentation System & Safe OOXML Motion Engine for AI Agents (`python-pptx` + `matplotlib`)**

一套面向 **Antigravity / Claude Code / Codex** 的开源 Agent Skill 与可复用 Python 演示工具库：用**暖大地杂志编辑风排版、去 AI 腔叙事方法论、300 DPI 同色系 Matplotlib 图表**与**原生 OOXML 丝滑浮入动画（修复 PowerPoint/WPS 回退死循环）**，告别千篇一律的 AI 蓝圆角卡片模板。

---

## Visual Preview / 效果预览

> All preview slides below are generated end-to-end by [`examples/demo_deck.py`](./examples/demo_deck.py) using synthetic data.

| Cover & Hairline Stat Strip | Chart Left + Discovery Callout |
| :---: | :---: |
| ![Cover Slide](./assets/preview-cover.png) | ![Chart and Callout](./assets/preview-chart-callout.png) |
| **Three-Line Mechanism Table** | **Focused Bar Chart + Stepped KPIs** |
| ![Comparison Table](./assets/preview-table.png) | ![Capacity Stress Test](./assets/preview-capacity.png) |

---

## Why Editorial Deck? / 为什么做这个 Skill？

Most AI-generated `.pptx` decks suffer from four recurring problems:
1. **AI Template Fatigue**: Dark navy title sandwiches, default cold blues (`#1E3A5F`, `#6A9BCC`), rounded white boxes with thick colored bars, and LibreOffice/WPS ghost drop shadows.
2. **Mismatched Charts**: Default Matplotlib charts sit inside stark white rectangles with spaghetti lines and overlapping legends.
3. **Broken Slide Animations**: Programmatic OOXML animations often break Back-arrow navigation (getting trapped replaying slide-entry animations on Slide 3 instead of returning to Slide 2) or make PowerPoint tables jitter.
4. **Generic Outlines**: One rigid structure forced onto every topic, packed with AI clichés instead of clear arguments and honest boundaries.

**Editorial Deck** solves all four as a single progressive-disclosure Agent Skill + reusable Python library:

- **Warm-Editorial Design System** (`references/design-system.md`): 100% warm-ivory canvas (`#FAF9F5`) + warm-oat dividers (`#F0EEE6`), projection-calibrated stone ink (`#3F3D38`), bilingual Sans+Serif font binding (`a:ea` + `a:cs`), complete shadow stripping (`a:effectLst` + `a:effectRef idx="0"`), and 3 built-in warm palettes (`terracotta`, `forest`, `ochre`).
- **4 Topic-Agnostic Narrative Archetypes** (`references/narrative-patterns.md`): Works for **Finance / Quant Roadshows**, **Strategy / Product Pitches**, **Academic / Technical Talks**, and **Executive Reviews** — with Outline-First alignment, separate Appendix Deck offloading, and honest-boundaries copy rules.
- **8 Composable 16:9 Editorial Layouts** (`references/layout-catalog.md`): Mix and match magazine grids without repeating boilerplate layouts.
- **Matched 300 DPI Matplotlib Theme** (`scripts/chart_theme.py`): Seamless `#FAF9F5` canvas, foreground/background hierarchy, direct right-end labels, neutral stacked-bar legends, and zero-overlap rules.
- **Silky OOXML Float-In + Safe Back-Navigation** (`scripts/editorial_kit.py`):
  - Cross-Fade (`fade thruBlk="0"`) on content slides + horizontal magazine Push (`push dir="r"`) on section dividers & closing slide;
  - 460ms decelerated Float-In (`decel="100000"`, `ppt_y +0.022 → 0`), with tables automatically downgraded to pure fade (`presetID="10"`) to avoid `<p:graphicFrame>` jitter;
  - **Safe Back-Navigation Fix**: Sets `prevAc="skipTimed"` on `<p:seq>` and triggers auto-entry via `<p:cond delay="indefinite"/>` + `<p:cond evt="onBegin" delay="0"><p:tn val="mainSeqId"/></p:cond>` + `nodeType="withEffect"` (zero bare `delay="0"` traps!). Also supports `animation_mode="transitions_only"`.
- **Automated Verification Gate** (`scripts/validate_pptx.py`): Checks every slide for dangling `spid`s, duplicate `cTn` IDs, missing transitions, missing `prevAc="skipTimed"`, bare `delay="0"` traps, and table motion bugs.

---

## Install as an Agent Skill / 作为 Skill 安装

Works with **Antigravity**, **Claude Code**, **Codex**, or any agent supporting the `.agents/skills/` convention:

```bash
# Global install (available across all projects)
git clone https://github.com/byhenryz/editorial-deck.git ~/.agents/skills/editorial-deck

# Or project-local install
git clone https://github.com/byhenryz/editorial-deck.git .agents/skills/editorial-deck
```

Once installed, simply prompt your agent:
> "Use the `editorial-deck` skill to plan and build a 14-slide deck for [your topic]. Let's confirm the outline first before generating code."

---

## Quick Start (Python Standalone) / 本地运行示例

### Prerequisites
- Python 3.10+
- Python packages: `pip install -r requirements.txt`
- Optional (for PDF/PNG visual QA export): LibreOffice (`soffice`) + Poppler (`pdftoppm`)

```bash
pip install -r requirements.txt

# 1. Generate the 6-slide showcase deck + 300 DPI warm charts + PDF/PNG previews
python examples/demo_deck.py

# 2. Validate OOXML animations, transitions, and back-navigation safety
python scripts/validate_pptx.py examples/out/demo_deck.pptx
```

### Minimal Code Example

```python
from pathlib import Path
from scripts.editorial_kit import EditorialDeck, track_ids

deck = EditorialDeck(
    theme="terracotta",          # "terracotta" | "forest" | "ochre"
    total_slides=4,
    footer_text="My Research Brief  ·  2026",
    animation_mode="float_in",   # "float_in" | "transitions_only"
)
t = deck.theme

deck.add_cover_slide(
    eyebrow="RESEARCH BRIEF  ·  Q4 REVIEW",
    title="Clear Arguments,\nCalm Editorial Typography",
    subtitle="Warm ivory canvas · 300 DPI matched charts · Safe OOXML motion",
    stats=[
        ("Net Return", "+14.2%", "After execution costs\nBefore fund fees", t.primary_deep),
        ("Max Drawdown", "-11.4%", "Shallower than benchmark\nAcross full sample", t.tertiary_deep),
        ("Turnover", "2.7%", "Single-side per rebalance\nRank-buffer controlled", t.secondary_deep),
        ("Capacity", "500M", "Tested at 5% ADV cap\n3-day split scenario", t.ink),
    ],
    author_line="Author / Team Name",
    meta_line="github.com/byhenryz/editorial-deck",
)

deck.save(Path("my_deck.pptx"))
```

---

## Repository Structure / 目录结构

```text
editorial-deck/
├── SKILL.md                      # Progressive-disclosure Agent Skill entrypoint
├── README.md                     # Bilingual project overview & quickstart
├── LICENSE                       # MIT License
├── requirements.txt              # Python dependencies
├── assets/                       # Rendered PNG preview gallery
├── references/
│   ├── design-system.md          # Warm palette presets, typography & anti-AI-slop rules
│   ├── narrative-patterns.md     # 4 topic-agnostic story frameworks & editing discipline
│   ├── layout-catalog.md         # 8 magazine-grade 16:9 slide archetypes
│   └── chart-guidelines.md       # Matplotlib warm-earth 300 DPI rules & zero-overlap checklist
├── scripts/
│   ├── editorial_kit.py          # Reusable python-pptx layout primitives & OOXML motion engine
│   ├── chart_theme.py            # Matching Matplotlib warm-editorial theme helpers
│   └── validate_pptx.py          # Automated OOXML transition/animation/back-nav validator
└── examples/
    └── demo_deck.py              # Self-contained 6-slide showcase generator
```

---

## License

Released under the [MIT License](./LICENSE). Feel free to use, adapt, and share!
