# Warm-Editorial Design System

This design system produces calm, authoritative, magazine-grade slides inspired by modern institutional research reports and editorial web typography. It intentionally rejects generic AI slide templates.

---

## 1. Non-Negotiable Anti-AI-Slop Guardrails

| Anti-Pattern (Avoid) | Editorial Replacement (Use) |
|---|---|
| Dark/navy title & closing "sandwich" slides | 100% light warm-ivory canvas (`#FAF9F5`) with soft warm-oat (`#F0EEE6`) section dividers |
| Default AI cold blues & purples (`#1E3A5F`, `#6A9BCC`, `#6366F1`) | Warm earth & mineral accents (Terracotta, Sage, Ochre, Brick) |
| Rounded white cards + thick colored top/left bars + drop shadows | Hairline `1px` rules (`0.012 in`), short accent micro-bars (`0.36–0.42 in`), generous whitespace, zero shadows |
| Colored circles with generic icons next to every bullet | Numbered serif/sans eyebrows (`01`, `02`), clean typographic hierarchy, high-signal numbers |
| Low-contrast light-gray body text (`#888888`) that disappears on projectors | Projection-calibrated warm stone (`#3F3D38`) and legible muted labels (`#69655D`) |
| Cluttered `Source: ...` micro-footnotes at the bottom of every slide | Clean 1-line deck identifier in the footer; move data citations to the technical report or Appendix Deck |

---

## 2. Built-in Color Themes

All themes share the same light architectural foundation and projection-safe neutral ink scale.

### Shared Foundation Tokens
| Token | Hex | Usage |
|---|---|---|
| `BG_IVORY` | `#FAF9F5` | Main slide background & Matplotlib figure canvas |
| `BG_OAT` | `#F0EEE6` | Section divider canvas & closing slide canvas |
| `BG_BAND` | `#F3F1E9` | Subtle table alternating row / callout tint |
| `INK` | `#141413` | Primary headlines, table headers, key body anchors |
| `STONE` | `#3F3D38` | Body prose (darkened for classroom & conference projectors) |
| `MUTED` | `#69655D` | Eyebrow counters, axis ticks, footers, secondary labels |
| `HAIRLINE` | `#DFDDD4` | Structural horizontal/vertical divider rules |
| `GHOST` | `#D7D3C8` | Giant decorative chapter numerals (`01`, `02`) on section dividers |

### Accent Presets

#### Preset 1: `terracotta` (Default — Finance, Research, Product Strategy)
- **Primary (`PRIMARY` / `PRIMARY_DEEP`)**: `#D97757` / `#BE5A39` — Main subject, flagship metric, highlight column
- **Secondary (`SECONDARY` / `SECONDARY_DEEP`)**: `#6B8058` / `#4F623E` — Defensive / peer comparison / positive counterpoint
- **Tertiary (`TERTIARY` / `TERTIARY_DEEP`)**: `#B4844C` / `#845A2B` — Baseline / benchmark / historical anchor
- **Alert (`ALERT`)**: `#A63D33` — Counter-example, risk threshold, red-line cap, debugging trap
- **Soft Callout Fill (`PRIMARY_TINT`)**: `#F5E9E3` — Highlight box fill for key discoveries or featured table row

#### Preset 2: `forest` (Sustainability, Operations, Academic Systems)
- **Primary**: `#4F6D52` / `#38523B`
- **Secondary**: `#C46D45` / `#A4522E`
- **Tertiary**: `#A88952` / `#7C6233`
- **Alert**: `#A63D33`
- **Soft Callout Fill**: `#E9EFE8`

#### Preset 3: `ochre` (History, Policy, Executive Reviews, Consulting)
- **Primary**: `#A97538` / `#845824`
- **Secondary**: `#5C7263` / `#435649`
- **Tertiary**: `#C86A4B` / `#A34E33`
- **Alert**: `#9E3B33`
- **Soft Callout Fill**: `#F4EDE2`

---

## 3. Typography & Bilingual Font Discipline

Pairing **clean Sans headings** with **warm Serif body & numerals** creates instant editorial contrast — resembling high-end research publications rather than office memos.

| Role | English / Latin | Chinese (macOS / Cross-Platform) | Typical Size (16:9) |
|---|---|---|---|
| **Cover Title** | `Arial` (Bold) | `黑体-简` (or `PingFang SC` / `Microsoft YaHei`) | `34–38 pt` |
| **Section Title** | `Arial` (Bold) | `黑体-简` | `38–42 pt` |
| **Slide Action Headline** | `Arial` (Bold) | `黑体-简` | `20–22 pt` |
| **Section Eyebrow / Kicker** | `Arial` (Bold) | `黑体-简` | `10.5–11 pt` |
| **Hero KPI Numerals** | `Georgia` (Bold) | `宋体-简` | `30–40 pt` (cover/callout) |
| **Body Prose & Table Cells** | `Georgia` (Regular) | `宋体-简` (or `Noto Serif CJK SC`) | `10.8–13 pt` |
| **Footers & Captions** | `Georgia` | `宋体-简` | `9.2–10.2 pt` |

### Critical CJK XML Rule
In `python-pptx`, setting only `run.font.name` updates `<a:latin>`, leaving `<a:ea>` (East Asian) unset so PowerPoint/WPS falls back to ugly system defaults. Always set **both** `a:ea` and `a:cs` explicitly on `<a:rPr>` (handled automatically by `EditorialDeck.set_font`).

### Line Wrapping & Projection Hygiene
- **Minimum readable projection sizes**: Body prose `≥ 10.5 pt` (prefer `11–12.5 pt`), table cells `≥ 10.0 pt` (appendix dense tables `≥ 9.0 pt`), footers `≥ 9.0 pt`.
- **Prevent orphan characters**: Never allow 1–2 trailing Chinese characters (like `费）` or `。`) to wrap onto a lonely line inside stat subtitles or callouts — insert an explicit `\n` at a natural semantic break.
- **Line spacing**: `1.25–1.35×` for prose, `1.15×` for multi-line headlines.

---

## 4. Canvas Geometry (16:9 Widescreen — `13.333 × 7.500 in`)

- **Outer Margins**: Left `0.72 in`, Right `0.72 in` → Safe content width `11.89 in`.
- **Header Band**:
  - Eyebrow kicker at `y = 0.34 in` (left), page number `01 / 15` at `y = 0.34 in` (right, Serif).
  - Action headline at `y = 0.66 in` (`height = 0.56 in`).
  - Full-width hairline separator at `y = 1.30 in`.
- **Active Body Zone**: `y = 1.48 in` to `y = 6.92 in` (`height = 5.44 in`). Leave at least `0.20 in` whitespace above the footer!
- **Footer**: Single muted line at `y = 7.12 in`.

---

## 5. Shadow Elimination Rule (PowerPoint + LibreOffice + WPS)

Even when `shape.shadow.inherit = False` is set in `python-pptx`, LibreOffice Impress and WPS still render theme drop shadows if `<p:style><a:effectRef idx="2"/>` remains on the shape. Always apply both:
1. Replace `<a:effectLst>` inside `<p:spPr>` with an empty `<a:effectLst/>`.
2. Set `idx="0"` on `<a:effectRef>` inside `<p:style>`.
(Implemented in `disable_shadow()` inside `scripts/editorial_kit.py`.)
