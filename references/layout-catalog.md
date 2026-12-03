# Editorial Layout Catalog (16:9 — `13.333 × 7.500 in`)

Mix and match these 8 battle-tested magazine archetypes to keep visual rhythm fresh across a 12–16 slide deck. Avoid repeating the exact same layout more than twice in a row.

---

## Layout 1 — Cover With 4-Column Stat Strip
- **Best for**: Opening slide (Slide 1).
- **Canvas**: `BG_IVORY` (`#FAF9F5`).
- **Structure**:
  - Top-left accent bar (`x=0.72, y=0.58, w=0.65, h=0.04`) + eyebrow (`y=0.80`).
  - Large bold title (`y=1.28`, `34–38 pt`, 1–2 lines) + crisp 1-line subtitle (`y=2.84`, `13.5 pt`).
  - Full-width hairline at `y=3.55`, 4 equal stat columns (`col_w = 11.89 / 4`) separated by vertical hairlines (`x = 0.72 + i * col_w - 0.16`), bottom hairline at `y=5.72`.
  - Team / author line at `y=5.98`, metadata & repo/links line at `y=6.38`.
- **Animation**: Auto cascade across the 4 stat columns (`delay = 0, 100, 200, 300 ms`), zero clicks required.

## Layout 2 — Warm-Oat Section Divider
- **Best for**: Clean chapter transitions & multi-speaker handoffs.
- **Canvas**: `BG_OAT` (`#F0EEE6`), transition `push dir="r"`.
- **Structure**:
  - Top bar: deck title (left) + page number (right).
  - Left column (`x=0.68, y=1.55`): Giant serif ghost numeral (`01`, `02`, `120 pt`, `GHOST` `#D7D3C8`).
  - Right column (`x=4.35`): short accent bar (`y=2.30`), large bold chapter title (`y=2.55, 40 pt`), concise 1-line thesis subtitle (`y=3.52, 15 pt`), hairline (`y=4.55`), horizontal numbered TOC strip (`01`–`05`, `y=4.78`).
- **Animation**: Auto entry (`title` + staggered TOC items), zero extra clicks.

## Layout 3 — Horizontal Magazine List (4 Rows)
- **Best for**: Team roles, workflow stages, architecture layers, or project timeline.
- **Structure**:
  - 4 horizontal rows between `y=1.55` and `y=6.84` (`row_h = 1.28 in`), separated by full-width hairlines.
  - Left (`x=0.72, w=0.65`): oversized serif row index (`01`–`04`, `24 pt`, colored).
  - Middle (`x=1.48, w=2.90`): role/stage label + owner/subtitle.
  - Right (`x=4.55, w=8.05`): bold 1-line headline (`y+0.06`) + crisp 2-line description (`y+0.42`).
- **Animation**: Auto cascade (`i * 110 ms`) — crisp 15-second pass.

## Layout 4 — Dual Big-Number Contrast + 3 Pillars
- **Best for**: Problem/counter-example setup leading to 3 strategic goals.
- **Structure**:
  - Upper half (`y=1.56` to `y=4.22`): Two side-by-side stat/evidence columns (`x=0.72` and `x=6.92`, `w=5.68`), separated by a vertical hairline at `x=6.66`. Each starts with a giant serif metric (`40–44 pt`) + 2–3 lines of factual context.
  - Full-width hairline at `y=4.44`.
  - Lower half (`y=4.78`): 3 equal editorial note columns (`x = 0.72 + i * 4.10`, `w = 3.68`) with short colored top bars.
- **Animation**: Upper contrast auto-enters; Click 1 cascades the 3 lower pillars.

## Layout 5 — Chart Left + Highlight Callout & Takeaways Right
- **Best for**: Main empirical result + root-cause discovery / key interpretation.
- **Structure**:
  - Left (`x=0.52, y=1.46, w=8.10, h=5.32`): 300 DPI Matplotlib chart (`add_pic_fit`).
  - Right (`x=8.90, w=3.70`):
    - Top (`y=1.52, h=1.65`): Soft tinted callout box (`PRIMARY_TINT` fill + thin top accent rule) highlighting a breakthrough number or controlled experiment;
    - Middle (`y=3.36`): Hero KPI stat item (`34 pt` serif);
    - Bottom (`y=5.12`): Short editorial note answering "Why X instead of Y?".
- **Animation**: Chart auto-enters → Click 1 reveals callout box → Click 2 reveals KPI + note.

## Layout 6 — Full-Width Three-Line Mechanism Comparison Table
- **Best for**: Competitive positioning, architectural options, or plan comparison (replaces cluttered 2×2 + table splits).
- **Structure**:
  - Full-width table (`x=0.72, y=1.58, w=11.89, h=4.42`), **only horizontal rules** (no vertical grid boxes!): thick top border (`#141413`), header underline, subtle row hairlines (`#DFDDD4`), thick bottom border (`#141413`).
  - Highlight column (your approach / recommended option) shaded softly in `PRIMARY_TINT` with `PRIMARY_DEEP` text.
  - Generous cell font (`10.8–11.5 pt`) and cell padding.
  - Bottom takeaway line at `y=6.32` with short accent bar.
- **Animation**: Table auto-fades in (pure fade, never Float-In!) → Click 1 reveals bottom takeaway.

## Layout 7 — Single Focused Chart + 3 Stepped Hero Numbers
- **Best for**: Capacity/scale stress tests, latency/cost scenarios, or KPI funnels.
- **Structure**:
  - Left (`x=0.58, y=1.48, w=6.80, h=4.55`): Single clean bar/line chart (offload secondary log curves to Appendix Deck).
  - Right (`x=7.65, w=4.95`): Section sub-header at `y=1.55`, then 3 stacked horizontal stat rows (`y = 2.02, 3.36, 4.70`), each with giant left numeral (`30 pt` serif, `w=2.15`) + right title & 2-line explanation (`x=9.95, w=2.65`).
  - Full-width hairline at `y=6.12` + 2-line multi-scenario summary at `y=6.26`.
- **Animation**: Chart auto-enters → Click 1 cascades the 3 hero numbers → Click 2 reveals bottom summary.

## Layout 8 — Evidence Screenshot + External Callout Bar + 3 Boundaries (and Closing)
- **Best for**: Real-world proof / live tracking + candid limitations.
- **Structure**:
  - Left (`x=0.72, w=5.82`): Framed screenshot (`y=1.88, h=3.20`) with subtle hairline border → directly below (`y=5.22, h=1.08`), enlarged tinted external callout bar split into 2 columns so the back row can read key dates/metrics without squinting at tiny screenshot pixels → 1-line footnote at `y=6.42`.
  - Right (`x=6.92, w=5.68`): 3 stacked editorial notes (`y = 2.00, 3.74, 5.46`) stating honest boundaries & next steps.
- **Closing Slide**: `BG_OAT` canvas, `push` transition, optional repeatable pull-quote framed between two hairlines (`y=1.45–2.30`), centered thank-you headline (`40 pt`, `y=3.05`), short accent rule, subtitle, and centered team/links block (`y=4.92–6.40`).
