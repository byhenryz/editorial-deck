# Warm-Editorial Matplotlib Chart Guidelines

Embedded charts make or break a research or finance deck. Default Matplotlib blue/orange figures on white boxes instantly betray an AI-generated deck. Follow these rules so every chart blends seamlessly onto the `#FAF9F5` slide canvas.

---

## 1. Canvas & Styling Fundamentals
- Always call `apply_editorial_chart_style(theme="terracotta")` from `scripts/chart_theme.py` before creating a figure.
- **Canvas Color**: `figure.facecolor = "#FAF9F5"`, `axes.facecolor = "#FAF9F5"`, `savefig.facecolor = "#FAF9F5"` — zero white rectangle seams when embedded!
- **Resolution**: Always save at `dpi=300`, `bbox_inches="tight"`, `pad_inches=0.10`.
- **Spines & Grid**: Remove top and right spines; keep left/bottom spines subtle (`#D2CFC5`, `0.8 pt`); use faint dashed horizontal (or vertical for `barh`) gridlines (`#E6E3DA`, `0.65 pt`).
- **Unicode Minus**: Set `axes.unicode_minus = False` and configure CJK-capable sans fonts (`PingFang SC`, `Hiragino Sans GB`, `Heiti SC`, `Arial`, `DejaVu Sans`).

---

## 2. Visual Hierarchy (Stop Making Spaghetti Charts!)

When comparing 5–6 curves (e.g., models, strategies, cohorts, benchmarks):
1. **Highlight at most 2–3 primary series**:
   - Primary flagship: thick solid line (`lw=2.6–2.8`), `PRIMARY_DEEP`, highest `zorder=5`.
   - Secondary comparison: medium dashed/solid (`lw=1.7–1.9`), `SECONDARY_DEEP` or `TERTIARY_DEEP`, `zorder=3–4`.
2. **Demote baselines & noise to background**:
   - Thin muted warm-gray / pale-brick lines (`lw=1.1–1.25`, `alpha=0.80`, varied line styles `--`, `-.`, `:`), `zorder=2`.
3. **Prefer Direct Right-End Labels** (`add_end_labels`):
   - Extend `xlim` right margin by ~15–20% and place concise labels (`M4 +56.6%`, `Index -0.3%`) directly at the right endpoint of each curve, manually nudging overlapping y-values by a small delta so back-row viewers never have to dart between curve and legend.

---

## 3. Zero-Overlap Hygiene Checklist

Every chart must pass these 5 visual checks before embedding:
1. **Legends Outside or in Reserved Headroom**:
   - Prefer `ax.legend(loc="lower center", bbox_to_anchor=(0.48, 1.02), ncol=2 or 3, frameon=False)` above the axes.
   - If using an inside legend (`upper left` / `upper right`), explicitly raise `ylim` top (e.g., +15% above the local curve peak under the legend) OR lower `bbox_to_anchor` below any horizontal threshold line!
2. **Regime / Phase Labels in Open Whitespace**:
   - Never place `← Validation | Holdout →` near the bottom where a weak curve might cross it — place it in clear top whitespace with raised `ylim`.
3. **Peak & Trough Annotations**:
   - Place peak labels *above* the `y=0` line (raising `ylim` top slightly, e.g., `(-30, +5.4)`) so arrows never cross underwater drawdown curves.
4. **Neutral Swatch Legends for Multi-Hue Stacked Bars**:
   - When each horizontal stacked bar uses a different strategy hue (e.g., gold, terracotta, gray, green) with dark = Segment A and light = Segment B, build the legend with neutral dark/light patches (`#69655D` = "Segment A (dark)", `#C8C4BC` = "Segment B (light)") so viewers aren't confused by one strategy's color appearing in the legend.
5. **One Chart Message Per Main Slide**:
   - Never cram a bar chart AND a log-scale decay curve side-by-side onto a busy main slide with dense text. Put the crisp single-panel bar chart on the main slide and move the dual-panel log curve to the standalone **Appendix Deck**.
