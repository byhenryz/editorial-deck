#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
demo_deck.py — Self-contained 6-slide showcase for `editorial-deck`.

Uses purely synthetic illustrative data (zero private or proprietary inputs)
to demonstrate 6 core editorial slide archetypes, unified warm-earth Matplotlib
charts, and safe OOXML Float-In animations with prevAc="skipTimed".

Run:
  python examples/demo_deck.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from chart_theme import add_end_labels, apply_editorial_chart_style, clean_ax, save_editorial_fig
from editorial_kit import EditorialDeck, export_pdf_and_pngs, track_ids
from pptx.enum.text import PP_ALIGN

OUT_DIR = ROOT / "examples" / "out"
FIG_DIR = OUT_DIR / "figures"
ASSETS_DIR = ROOT / "assets"


def make_demo_charts() -> tuple[Path, Path]:
    """Generate two 300 DPI warm-earth charts with synthetic illustrative series."""
    pal = apply_editorial_chart_style("terracotta")
    rng = np.random.default_rng(42)

    # Chart 1: Multi-series evolution with foreground/background hierarchy & direct end labels
    n_pts = 160
    x = np.arange(n_pts)
    quarters = ["2023-Q1", "2023-Q3", "2024-Q1", "2024-Q3", "2025-Q1", "2025-Q3", "2026-Q1"]
    q_idx = np.linspace(0, n_pts - 1, len(quarters))

    base = 1.0 + np.cumsum(rng.normal(0.0002, 0.009, n_pts))
    high_turn = 1.0 + np.cumsum(rng.normal(-0.0012, 0.011, n_pts))
    peer = 1.0 + np.cumsum(rng.normal(0.0022, 0.0085, n_pts))
    core = 1.0 + np.cumsum(rng.normal(0.0031, 0.008, n_pts))
    base = 1.0 + (base - base[0]) * 0.90
    core = 1.0 + (core - core[0]) * 1.12
    peer = 1.0 + (peer - peer[0]) * 1.00
    high_turn = 1.0 + (high_turn - high_turn[0]) * 1.00

    fig, ax = plt.subplots(figsize=(8.6, 4.85))
    ax.axvline(95, color="#9B968D", ls=":", lw=1.0)
    ax.plot(x, base, label="基准指数", color="#4A4843", lw=1.2, ls=":", alpha=0.85, zorder=2)
    ax.plot(x, high_turn, label="高摩擦对照", color="#C49A95", lw=1.15, ls="-.", alpha=0.85, zorder=2)
    ax.plot(x, peer, label="扩展对照方案", color=pal["secondary_deep"], lw=1.8, ls="--", zorder=3)
    ax.plot(x, core, label="核心主方案", color=pal["primary_deep"], lw=2.7, ls="-", zorder=4)

    add_end_labels(
        ax,
        n_pts + 3,
        [
            (f"核心主方案 {(core[-1] - 1) * 100:+.1f}%", core[-1] + 0.012, pal["primary_deep"], True),
            (f"扩展对照 {(peer[-1] - 1) * 100:+.1f}%", peer[-1] - 0.012, pal["secondary_deep"], True),
            (f"基准指数 {(base[-1] - 1) * 100:+.1f}%", base[-1] + 0.012, "#4A4843", False),
            (f"高摩擦对照 {(high_turn[-1] - 1) * 100:+.1f}%", high_turn[-1] - 0.012, pal["alert"], False),
        ],
    )
    ax.set_xticks(q_idx)
    ax.set_xticklabels(quarters, fontsize=9.0)
    ax.set_xlim(-2, n_pts + 36)
    ymax = max(core.max(), peer.max()) + 0.16
    ymin = min(base.min(), high_turn.min()) - 0.08
    ax.set_ylim(ymin, ymax)
    ax.text(92, ymax - 0.06, "← 开发验证期", ha="right", fontsize=8.8, color=pal["sub"])
    ax.text(98, ymax - 0.06, "留后跟踪期 →", ha="left", fontsize=8.8, color=pal["sub"])
    ax.set_ylabel("累计净值（示例合成数据，初始 = 1.0）")
    clean_ax(ax)
    ax.legend(loc="lower center", bbox_to_anchor=(0.46, 1.02), ncol=4, fontsize=8.4, columnspacing=1.0)
    p1 = save_editorial_fig(fig, FIG_DIR / "demo_nav.png")

    # Chart 2: Clean single-panel grouped capacity/scale bar chart
    apply_editorial_chart_style("terracotta")
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    cats = ["单日执行\n(5% 约束)", "三日拆单\n(5% 约束)", "五日退出\n(5% 约束)"]
    v_a = [3.6, 10.2, 6.8]
    v_b = [1.4, 3.8, 2.9]
    v_c = [1.2, 3.4, 5.9]
    bx = np.arange(3)
    w = 0.25
    b1 = ax.bar(bx - w, v_a, w, label="主方案（大盘池）", color=pal["primary_deep"])
    b2 = ax.bar(bx, v_b, w, label="跨池对照（中盘池）", color=pal["secondary_deep"])
    b3 = ax.bar(bx + w, v_c, w, label="高摩擦反例", color="#B86B64")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.22, f"{h:.1f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold")
    ax.set_xticks(bx)
    ax.set_xticklabels(cats, fontsize=9.4)
    ax.set_ylabel("可承载规模上限（示例，亿元）", fontsize=9.8)
    ax.set_ylim(0, max(v_a) * 1.30)
    ax.set_title("多情景承载能力对比（示例数据）", fontsize=10.2, fontweight="bold", color=pal["ink"])
    clean_ax(ax)
    ax.legend(loc="upper right", fontsize=8.6)
    fig.tight_layout()
    p2 = save_editorial_fig(fig, FIG_DIR / "demo_bars.png")

    return p1, p2


def build_demo() -> Path:
    fig_nav, fig_bars = make_demo_charts()
    deck = EditorialDeck(
        theme="terracotta",
        total_slides=6,
        footer_text="Editorial Deck  ·  Warm-Editorial Slide System Showcase (Synthetic Data)",
        deck_short_title="Editorial Deck 示例演示",
        animation_mode="float_in",
    )
    t = deck.theme

    # Slide 1: Cover + 4-Column Stat Strip
    deck.add_cover_slide(
        eyebrow="EDITORIAL DECK  ·  暖大地杂志编辑风演示系统",
        title="让每一份研究与商业路演\n回归清晰叙事与克制审美",
        subtitle="100% 暖象牙白画布  ·  300 DPI 同色系数据图表  ·  原生 OOXML 丝滑浮入与安全回退",
        stats=[
            ("视觉画布", "100%", "暖象牙白与燕麦章节页\n零 AI 冷蓝与塑料阴影", t.primary_deep),
            ("动画与回退", "460 ms", "减速浮入 Float-In 动效\n支持 prevAc 安全回退", t.tertiary_deep),
            ("版式原型库", "8 类", "按叙事逻辑自由拼装\n不锁死单一行业模板", t.secondary_deep),
            ("校验闭环", "100%", "LibreOffice 逐页视觉查验\n+ OOXML 结构自动校验", t.ink),
        ],
        author_line="Editorial Deck Open-Source Skill  ·  Python-PPTX + Matplotlib + Native OOXML",
        meta_line="MIT License    |    Compatible with Antigravity · Claude Code · Codex    |    github.com/byhenryz/editorial-deck",
    )

    # Slide 2: Warm-Oat Section Divider
    deck.add_section_slide(
        num_str="01",
        title="核心框架与实证演示",
        subtitle="用清晰的主次视觉层次讲清机制、排坑发现与约束边界",
        toc_items=["曲线与排查高潮", "机制对比表", "容量与分级压测", "记忆点收尾"],
        page_no=2,
        accent=t.primary_deep,
    )

    # Slide 3: Chart Left + Highlight Discovery Callout & KPI Right
    s = deck.new_slide()
    deck.add_header(s, "01 实证演示", "先突出关键排坑发现，再用主次分层曲线呈现核心结果", 3)
    n1 = len(s.shapes)
    deck.add_pic_fit(s, fig_nav, 0.52, 1.46, 8.10, 5.32)
    fig_ids = track_ids(s, n1)

    n2 = len(s.shapes)
    deck.add_callout_box(
        s, 8.90, 1.52, 3.70, 1.66,
        eyebrow="关键排查 · 控制变量实验示例",
        headline="摩擦损耗 42% → 3%",
        body="通过单变量排查隔离隐藏的数据覆盖约束，避免无关缺值触发高频无谓换仓，再进行主模型对照。",
        accent=t.primary_deep,
    )
    callout_ids = track_ids(s, n2)

    n3 = len(s.shapes)
    deck.add_stat_item(
        s, 8.90, 3.38, 3.70,
        label="核心主方案年化表现（示例）",
        value="+14.2%",
        sub="最大回撤 −11.4% · 留后阶段保持稳健",
        accent=t.primary_deep,
        val_size=34.0,
    )
    deck.add_editorial_note(
        s, 8.90, 5.14, 3.70,
        heading="为何不选更复杂的扩展对照？",
        body="主方案少用一项高噪声衍生特征，在跨数据集测试中回撤更浅、参数更少，宁取稳健不追样本内极值。",
        accent=t.secondary_deep,
        head_size=12.2,
        body_size=10.6,
    )
    stat_ids = track_ids(s, n3)
    deck.attach_builds(s, [[(fig_ids, 0)], [(callout_ids, 0)], [(stat_ids, 0)]], auto_first=True)

    # Slide 4: Full-Width Three-Line Mechanism Comparison Table
    s = deck.new_slide()
    deck.add_header(s, "02 机制对比", "一张全宽三线表讲清机制差异，胜过杂乱的象限图与多框堆砌", 4)
    n1 = len(s.shapes)
    headers = ["比较维度", "被动基准路径", "高换手高频路径", "主观精选路径", "本示例方案"]
    rows = [
        ["谁做决策\n（规则来源）", "完全复制市场权重\n零主动筛选", "多周期短窗量价信号\n高维统计与算力驱动", "投研团队主观调研\n深度覆盖少数标的", "透明公开规则体系\n可复现、易跨池迁移"],
        ["何时调整\n（摩擦控制）", "仅随基准定期调整\n换手极低", "短周期高频换仓\n盘口冲击与滑点大", "偏中长期主观持有\n换手随判断波动", "固定节奏 + 缓冲带\n将无谓噪音留在区外"],
        ["成本结构\n（净值保留）", "极低固定费率\n无业绩提成", "固定费叠高额提成\n交易摩擦侵蚀显著", "较高固定管理费\n依赖团队稳定性", "低摩擦叠加阶梯费率\n优先保障费后留存"],
        ["适用边界\n（诚实取舍）", "承担完整市场波动\n无主动下行缓冲", "资金规模扩大后\n流动性衰减较快", "风格一致性易受\n人员变更影响", "极端成长单边行情\n弹性弱于高贝塔方案"],
    ]
    deck.add_editorial_table(
        s, 0.72, 1.58, 11.89, 4.44,
        headers=headers, rows=rows, font_size=10.8,
        col_widths=[1.89, 2.45, 2.50, 2.45, 2.60],
        left_align_cols={0, 1, 2, 3, 4},
        highlight_col=4,
    )
    tbl_ids = track_ids(s, n1)

    n2 = len(s.shapes)
    deck.add_rule(s, 0.72, 6.26, 11.89, 0.012, t.hairline)
    deck.add_rule(s, 0.72, 6.26, 0.42, 0.028, t.secondary_deep)
    deck.add_tb(
        s, 0.72, 6.42, 11.89, 0.42,
        "编辑原则：只按“谁决策、何时调整、怎样收费、边界在哪”横向对比机制差异，表格对象自动降级为纯淡入动画防止抖动。",
        size=11.6, bold=True, color=t.ink, is_heading=True,
    )
    note_ids = track_ids(s, n2)
    deck.attach_builds(s, [[(tbl_ids, 0)], [(note_ids, 0)]], auto_first=True)

    # Slide 5: Single Focused Bar Chart + 3 Stepped Hero Numbers
    s = deck.new_slide()
    deck.add_header(s, "03 压测与边界", "把复杂对数曲线剥离至独立备查，主页面放大三组核心情景数字", 5)
    n1 = len(s.shapes)
    deck.add_pic_fit(s, fig_bars, 0.58, 1.48, 6.80, 4.55)
    fig_ids = track_ids(s, n1)

    n_h = len(s.shapes)
    deck.add_tb(s, 7.65, 1.54, 4.95, 0.30, "以 5 亿元目标规模为例（5% 参与率压测）", size=12.4, bold=True, color=t.ink, is_heading=True)
    hdr_ids = track_ids(s, n_h)

    rows_kpi = [
        ("36 / 180 期", "单日集中执行超限", "尾部低成交日出现单股触及参与率红线", t.alert),
        ("4 / 180 期", "拆单三日执行后", "拆单显著缓解冲击，但极端冷清日仍有余尾", t.primary_deep),
        ("1 / 181 期", "五日全量退出测试", "仅单个截面接近退出红线，流动性边界清晰", t.secondary_deep),
    ]
    kpi_groups = [(hdr_ids, 0)]
    for i, (num, h, desc, col) in enumerate(rows_kpi):
        y = 2.02 + i * 1.34
        n_c = len(s.shapes)
        deck.add_rule(s, 7.65, y, 4.95, 0.012, t.hairline)
        deck.add_rule(s, 7.65, y, 0.40, 0.028, col)
        deck.add_tb(s, 7.65, y + 0.24, 2.35, 0.65, num, size=26.5, bold=True, color=col, force_serif=True)
        deck.add_tb(s, 10.06, y + 0.16, 2.54, 0.30, h, size=11.8, bold=True, color=t.ink, is_heading=True)
        deck.add_tb(s, 10.06, y + 0.50, 2.54, 0.66, desc, size=10.4, color=t.stone, line_spacing=1.28)
        kpi_groups.append((track_ids(s, n_c), 80 + i * 120))

    n3 = len(s.shapes)
    deck.add_rule(s, 0.72, 6.14, 11.89, 0.012, t.hairline)
    deck.add_tb(
        s, 0.72, 6.28, 11.89, 0.58,
        "主动陈述边界：主正稿只留后排一眼能读懂的三组情景数字；完整的对数刻度市场冲击曲线与敏感性表放进独立技术备查文件。",
        size=10.8, color=t.stone, line_spacing=1.30,
    )
    bot_ids = track_ids(s, n3)
    deck.attach_builds(s, [[(fig_ids, 0)], kpi_groups, [(bot_ids, 0)]], auto_first=True)

    # Slide 6: Warm-Oat Pull-Quote Closing Slide
    deck.add_closing_slide(
        pull_quote="少一点 AI 模板装饰，多一分清晰叙事、真实数据与克制留白",
        thank_you="感谢聆听 · 欢迎交流",
        subtitle="Editorial Deck — 可复用、可开源的杂志编辑风 PPT 制作系统",
        author_line="Python-PPTX  ·  Matplotlib Warm-Earth Theme  ·  Safe OOXML Float-In Engine",
        links_lines=[
            "支持主题：Terracotta（默认） / Forest / Ochre  |  支持全动画与纯过渡双模式",
            "GitHub 开源仓库：https://github.com/byhenryz/editorial-deck",
        ],
        page_no=6,
    )

    out_pptx = OUT_DIR / "demo_deck.pptx"
    out_pdf = OUT_DIR / "demo_deck.pdf"
    prev_dir = OUT_DIR / "preview"
    deck.save(out_pptx)
    pngs = export_pdf_and_pngs(out_pptx, out_pdf, prev_dir, dpi=150)

    # Copy 3 representative showcase slides into assets/ for README gallery
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for src_idx, dst_name in [(1, "preview-cover.png"), (3, "preview-chart-callout.png"), (4, "preview-table.png"), (5, "preview-capacity.png")]:
        matches = [p for p in pngs if p.stem.endswith(f"-{src_idx}") or p.stem.endswith(f"-{src_idx:02d}")]
        if matches:
            (ASSETS_DIR / dst_name).write_bytes(matches[0].read_bytes())

    print(f"Demo deck generated: {out_pptx} ({len(pngs)} slides rendered)")
    return out_pptx


if __name__ == "__main__":
    build_demo()
