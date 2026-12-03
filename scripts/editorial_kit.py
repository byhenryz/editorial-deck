# -*- coding: utf-8 -*-
"""
editorial_kit.py — Warm-Editorial Python-PPTX Toolkit & Safe OOXML Motion Engine.

Provides publication-grade 16:9 slide primitives, shadow stripping (PowerPoint /
WPS / LibreOffice), bilingual Sans+Serif font binding (a:ea / a:cs), three-line
editorial tables, smooth Cross-Fade / Push transitions, and decelerated Float-In
animations with safe back-navigation (prevAc="skipTimed" + evt="onBegin").

License: MIT
"""
from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.500)


@dataclass(frozen=True)
class EditorialTheme:
    """Warm-editorial color tokens calibrated for both screen and projector contrast."""

    name: str
    bg_ivory: RGBColor
    bg_oat: RGBColor
    bg_band: RGBColor
    bg_header: RGBColor
    ink: RGBColor
    stone: RGBColor
    muted: RGBColor
    hairline: RGBColor
    ghost: RGBColor
    primary: RGBColor
    primary_deep: RGBColor
    primary_tint: RGBColor
    secondary: RGBColor
    secondary_deep: RGBColor
    tertiary: RGBColor
    tertiary_deep: RGBColor
    alert: RGBColor


THEMES: dict[str, EditorialTheme] = {
    "terracotta": EditorialTheme(
        name="terracotta",
        bg_ivory=RGBColor(0xFA, 0xF9, 0xF5),
        bg_oat=RGBColor(0xF0, 0xEE, 0xE6),
        bg_band=RGBColor(0xF3, 0xF1, 0xE9),
        bg_header=RGBColor(0xE8, 0xE5, 0xDC),
        ink=RGBColor(0x14, 0x14, 0x13),
        stone=RGBColor(0x3F, 0x3D, 0x38),
        muted=RGBColor(0x69, 0x65, 0x5D),
        hairline=RGBColor(0xDF, 0xDD, 0xD4),
        ghost=RGBColor(0xD7, 0xD3, 0xC8),
        primary=RGBColor(0xD9, 0x77, 0x57),
        primary_deep=RGBColor(0xBE, 0x5A, 0x39),
        primary_tint=RGBColor(0xF5, 0xE9, 0xE3),
        secondary=RGBColor(0x6B, 0x80, 0x58),
        secondary_deep=RGBColor(0x4F, 0x62, 0x3E),
        tertiary=RGBColor(0xB4, 0x84, 0x4C),
        tertiary_deep=RGBColor(0x84, 0x5A, 0x2B),
        alert=RGBColor(0xA6, 0x3D, 0x33),
    ),
    "forest": EditorialTheme(
        name="forest",
        bg_ivory=RGBColor(0xFA, 0xF9, 0xF5),
        bg_oat=RGBColor(0xEE, 0xF0, 0xE8),
        bg_band=RGBColor(0xF1, 0xF3, 0xEC),
        bg_header=RGBColor(0xE4, 0xE8, 0xDE),
        ink=RGBColor(0x14, 0x14, 0x13),
        stone=RGBColor(0x3F, 0x3D, 0x38),
        muted=RGBColor(0x66, 0x68, 0x60),
        hairline=RGBColor(0xDC, 0xDF, 0xD5),
        ghost=RGBColor(0xD2, 0xD7, 0xCA),
        primary=RGBColor(0x4F, 0x6D, 0x52),
        primary_deep=RGBColor(0x38, 0x52, 0x3B),
        primary_tint=RGBColor(0xE9, 0xEF, 0xE8),
        secondary=RGBColor(0xC4, 0x6D, 0x45),
        secondary_deep=RGBColor(0xA4, 0x52, 0x2E),
        tertiary=RGBColor(0xA8, 0x89, 0x52),
        tertiary_deep=RGBColor(0x7C, 0x62, 0x33),
        alert=RGBColor(0xA6, 0x3D, 0x33),
    ),
    "ochre": EditorialTheme(
        name="ochre",
        bg_ivory=RGBColor(0xFA, 0xF9, 0xF5),
        bg_oat=RGBColor(0xF2, 0xEE, 0xE4),
        bg_band=RGBColor(0xF5, 0xF1, 0xE7),
        bg_header=RGBColor(0xEA, 0xE3, 0xD5),
        ink=RGBColor(0x14, 0x14, 0x13),
        stone=RGBColor(0x3F, 0x3D, 0x38),
        muted=RGBColor(0x6B, 0x66, 0x5C),
        hairline=RGBColor(0xE1, 0xDC, 0xD0),
        ghost=RGBColor(0xD9, 0xD2, 0xC3),
        primary=RGBColor(0xA9, 0x75, 0x38),
        primary_deep=RGBColor(0x84, 0x58, 0x24),
        primary_tint=RGBColor(0xF4, 0xED, 0xE2),
        secondary=RGBColor(0x5C, 0x72, 0x63),
        secondary_deep=RGBColor(0x43, 0x56, 0x49),
        tertiary=RGBColor(0xC8, 0x6A, 0x4B),
        tertiary_deep=RGBColor(0xA3, 0x4E, 0x33),
        alert=RGBColor(0x9E, 0x3B, 0x33),
    ),
}


def disable_shadow(shape) -> None:
    """Strip both direct effectLst shadows and PowerPoint/LibreOffice style effectRef shadows."""
    shape.shadow.inherit = False
    sp_pr = shape._element.spPr
    for el in list(sp_pr):
        if el.tag.endswith("effectLst"):
            sp_pr.remove(el)
    sp_pr.append(OxmlElement("a:effectLst"))
    style = shape._element.find(qn("p:style"))
    if style is not None:
        eff_ref = style.find(qn("a:effectRef"))
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def track_ids(slide, start_len: int) -> list[int]:
    """Return shape_ids of shapes added to `slide` after `start_len`."""
    return [sh.shape_id for sh in list(slide.shapes)[start_len:]]


def add_slide_transition(slide, kind: str = "fade", spd: str = "fast") -> None:
    """
    Attach a native OOXML slide transition:
      - kind="fade": gentle Cross-Fade without black flash (content slides)
      - kind="push": horizontal magazine Push from right (section dividers & closing)
    """
    sld = slide._element
    for old in sld.findall(f"{{{P_NS}}}transition"):
        sld.remove(old)
    trans = etree.Element(f"{{{P_NS}}}transition", spd=spd, advClick="1")
    if kind == "push":
        etree.SubElement(trans, f"{{{P_NS}}}push", dir="r")
    else:
        etree.SubElement(trans, f"{{{P_NS}}}fade", thruBlk="0")
    clr_map = sld.find(f"{{{P_NS}}}clrMapOvr")
    c_sld = sld.find(f"{{{P_NS}}}cSld")
    anchor = clr_map if clr_map is not None else c_sld
    if anchor is not None:
        anchor.addnext(trans)
    else:
        sld.append(trans)


def add_smooth_builds(
    slide,
    steps: Sequence[Sequence[tuple[Sequence[int], int]]],
    dur_ms: int = 460,
    auto_first: bool = True,
    float_delta: float = 0.022,
    animation_mode: str = "float_in",
) -> None:
    """
    Inject native OOXML Float-In animations (fade + subtle decelerated upward glide)
    with safe back-navigation across PowerPoint, WPS, and Keynote:

      1. <p:seq concurrent="1" prevAc="skipTimed" nextAc="seek"> skips auto-timed
         entry steps when pressing Back (Left Arrow / Backspace).
      2. Auto-entry step 0 uses <p:cond delay="indefinite"/> +
         <p:cond evt="onBegin" delay="0"><p:tn val="mainSeqId"/></p:cond> +
         nodeType="withEffect" so rewinding never loops on step 0.
      3. Tables (<p:graphicFrame>) automatically use pure fade (presetID="10")
         to prevent jitter in PowerPoint / WPS.
      4. Set animation_mode="transitions_only" to strip all <p:timing> nodes for
         guaranteed 1-click Back navigation everywhere.
    """
    sld = slide._element
    for old in sld.findall(f"{{{P_NS}}}timing"):
        sld.remove(old)

    if animation_mode == "transitions_only":
        return

    valid_steps: list[list[tuple[list[int], int]]] = []
    for step in steps:
        sub = [(list(ids), int(delay)) for ids, delay in step if ids]
        if sub:
            valid_steps.append(sub)
    if not valid_steps:
        return

    table_spids = {sh.shape_id for sh in slide.shapes if sh.has_table}

    next_id = [1]

    def alloc_id() -> str:
        val = str(next_id[0])
        next_id[0] += 1
        return val

    timing = etree.Element(f"{{{P_NS}}}timing")
    tn_lst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
    root_par = etree.SubElement(tn_lst, f"{{{P_NS}}}par")
    root_ctn = etree.SubElement(
        root_par,
        f"{{{P_NS}}}cTn",
        id=alloc_id(),
        dur="indefinite",
        restart="never",
        nodeType="tmRoot",
    )
    root_children = etree.SubElement(root_ctn, f"{{{P_NS}}}childTnLst")

    seq = etree.SubElement(
        root_children,
        f"{{{P_NS}}}seq",
        concurrent="1",
        prevAc="skipTimed",
        nextAc="seek",
    )
    main_seq_id = alloc_id()
    seq_ctn = etree.SubElement(
        seq,
        f"{{{P_NS}}}cTn",
        id=main_seq_id,
        dur="indefinite",
        nodeType="mainSeq",
    )
    seq_children = etree.SubElement(seq_ctn, f"{{{P_NS}}}childTnLst")

    animated_spids: list[int] = []
    seen_spids: set[int] = set()

    for s_idx, step in enumerate(valid_steps):
        is_auto_step = auto_first and (s_idx == 0)

        c_par = etree.SubElement(seq_children, f"{{{P_NS}}}par")
        c_ctn = etree.SubElement(c_par, f"{{{P_NS}}}cTn", id=alloc_id(), fill="hold")
        c_st = etree.SubElement(c_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(c_st, f"{{{P_NS}}}cond", delay="indefinite")
        if is_auto_step:
            on_begin = etree.SubElement(c_st, f"{{{P_NS}}}cond", evt="onBegin", delay="0")
            etree.SubElement(on_begin, f"{{{P_NS}}}tn", val=main_seq_id)
        c_children = etree.SubElement(c_ctn, f"{{{P_NS}}}childTnLst")

        w_par = etree.SubElement(c_children, f"{{{P_NS}}}par")
        w_ctn = etree.SubElement(w_par, f"{{{P_NS}}}cTn", id=alloc_id(), fill="hold")
        w_st = etree.SubElement(w_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(w_st, f"{{{P_NS}}}cond", delay="0")
        w_children = etree.SubElement(w_ctn, f"{{{P_NS}}}childTnLst")

        is_first_in_step = True
        for spids, delay_ms in step:
            for spid in spids:
                if spid in seen_spids:
                    continue
                seen_spids.add(spid)
                animated_spids.append(spid)

                if is_first_in_step:
                    node_type = "withEffect" if is_auto_step else "clickEffect"
                    is_first_in_step = False
                else:
                    node_type = "withEffect"

                eff_delay = (60 + delay_ms) if is_auto_step else delay_ms
                use_float = (spid not in table_spids) and (float_delta > 0) and (animation_mode == "float_in")
                e_par = etree.SubElement(w_children, f"{{{P_NS}}}par")
                e_ctn = etree.SubElement(
                    e_par,
                    f"{{{P_NS}}}cTn",
                    id=alloc_id(),
                    presetID=("42" if use_float else "10"),
                    presetClass="entr",
                    presetSubtype="0",
                    fill="hold",
                    nodeType=node_type,
                )
                e_st = etree.SubElement(e_ctn, f"{{{P_NS}}}stCondLst")
                etree.SubElement(e_st, f"{{{P_NS}}}cond", delay=str(eff_delay))
                e_children = etree.SubElement(e_ctn, f"{{{P_NS}}}childTnLst")

                # 1. Reveal visibility
                set_el = etree.SubElement(e_children, f"{{{P_NS}}}set")
                set_bhvr = etree.SubElement(set_el, f"{{{P_NS}}}cBhvr")
                set_ctn = etree.SubElement(set_bhvr, f"{{{P_NS}}}cTn", id=alloc_id(), dur="1", fill="hold")
                set_st = etree.SubElement(set_ctn, f"{{{P_NS}}}stCondLst")
                etree.SubElement(set_st, f"{{{P_NS}}}cond", delay="0")
                etree.SubElement(etree.SubElement(set_bhvr, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
                attr = etree.SubElement(etree.SubElement(set_bhvr, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName")
                attr.text = "style.visibility"
                etree.SubElement(etree.SubElement(set_el, f"{{{P_NS}}}to"), f"{{{P_NS}}}strVal", val="visible")

                # 2. Gentle opacity fade
                anim_fx = etree.SubElement(e_children, f"{{{P_NS}}}animEffect", transition="in", filter="fade")
                fx_bhvr = etree.SubElement(anim_fx, f"{{{P_NS}}}cBhvr")
                etree.SubElement(fx_bhvr, f"{{{P_NS}}}cTn", id=alloc_id(), dur=str(dur_ms))
                etree.SubElement(etree.SubElement(fx_bhvr, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))

                # 3. Decelerated upward float (emulates Apple/PowerPoint Float-In)
                if use_float:
                    anim_y = etree.SubElement(e_children, f"{{{P_NS}}}anim", calcmode="lin", valueType="num")
                    y_bhvr = etree.SubElement(anim_y, f"{{{P_NS}}}cBhvr", additive="base")
                    etree.SubElement(
                        y_bhvr, f"{{{P_NS}}}cTn", id=alloc_id(), dur=str(dur_ms), decel="100000", fill="hold"
                    )
                    etree.SubElement(etree.SubElement(y_bhvr, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=str(spid))
                    y_attr = etree.SubElement(etree.SubElement(y_bhvr, f"{{{P_NS}}}attrNameLst"), f"{{{P_NS}}}attrName")
                    y_attr.text = "ppt_y"
                    tav_lst = etree.SubElement(anim_y, f"{{{P_NS}}}tavLst")
                    t0 = etree.SubElement(tav_lst, f"{{{P_NS}}}tav", tm="0")
                    etree.SubElement(etree.SubElement(t0, f"{{{P_NS}}}val"), f"{{{P_NS}}}strVal", val=f"#ppt_y+{float_delta:.3f}")
                    t1 = etree.SubElement(tav_lst, f"{{{P_NS}}}tav", tm="100000")
                    etree.SubElement(etree.SubElement(t1, f"{{{P_NS}}}val"), f"{{{P_NS}}}strVal", val="#ppt_y")

    prev_cond = etree.SubElement(seq, f"{{{P_NS}}}prevCondLst")
    p_cond = etree.SubElement(prev_cond, f"{{{P_NS}}}cond", evt="onPrev", delay="0")
    etree.SubElement(etree.SubElement(p_cond, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")

    next_cond = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
    n_cond = etree.SubElement(next_cond, f"{{{P_NS}}}cond", evt="onNext", delay="0")
    etree.SubElement(etree.SubElement(n_cond, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")

    bld_lst = etree.SubElement(timing, f"{{{P_NS}}}bldLst")
    for spid in animated_spids:
        etree.SubElement(bld_lst, f"{{{P_NS}}}bldP", spid=str(spid), grpId="0", animBg="1")

    trans = sld.find(f"{{{P_NS}}}transition")
    clr_map = sld.find(f"{{{P_NS}}}clrMapOvr")
    c_sld = sld.find(f"{{{P_NS}}}cSld")
    anchor = trans if trans is not None else (clr_map if clr_map is not None else c_sld)
    if anchor is not None:
        anchor.addnext(timing)
    else:
        sld.append(timing)


def set_cell_borders(cell, top_hex: str | None = None, bottom_hex: str | None = None, sz_pt: float = 0.6) -> None:
    """Apply clean horizontal-only editorial table rules (zero vertical grid lines)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        old = tc_pr.find(qn(tag))
        if old is not None:
            tc_pr.remove(old)
    w_emu = str(int(sz_pt * 12700))
    for tag, col in (("a:lnL", None), ("a:lnR", None), ("a:lnT", top_hex), ("a:lnB", bottom_hex)):
        ln = OxmlElement(tag)
        ln.set("w", w_emu)
        if col:
            sf = OxmlElement("a:solidFill")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", col)
            sf.append(srgb)
            ln.append(sf)
        else:
            ln.append(OxmlElement("a:noFill"))
        tc_pr.append(ln)


class EditorialDeck:
    """High-level builder for warm-editorial 16:9 PowerPoint presentations."""

    def __init__(
        self,
        theme: str | EditorialTheme = "terracotta",
        total_slides: int = 12,
        footer_text: str = "",
        deck_short_title: str = "",
        animation_mode: str = "float_in",
        font_head_en: str = "Arial",
        font_head_cn: str = "黑体-简",
        font_body_en: str = "Georgia",
        font_body_cn: str = "宋体-简",
    ) -> None:
        self.theme = THEMES[theme] if isinstance(theme, str) else theme
        self.total_slides = total_slides
        self.footer_text = footer_text
        self.deck_short_title = deck_short_title or footer_text
        self.animation_mode = animation_mode
        self.font_head_en = font_head_en
        self.font_head_cn = font_head_cn
        self.font_body_en = font_body_en
        self.font_body_cn = font_body_cn

        self.prs = Presentation()
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        self._blank = self.prs.slide_layouts[6]

    def new_slide(self):
        return self.prs.slides.add_slide(self._blank)

    def set_bg(self, slide, color: RGBColor | None = None) -> None:
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = color or self.theme.bg_ivory

    def set_font(
        self,
        run,
        size_pt: float,
        bold: bool = False,
        color: RGBColor | None = None,
        is_heading: bool = False,
        force_serif: bool = False,
    ) -> None:
        if force_serif:
            en_font, cn_font = self.font_body_en, self.font_body_cn
        else:
            en_font = self.font_head_en if is_heading else self.font_body_en
            cn_font = self.font_head_cn if is_heading else self.font_body_cn
        run.font.size = Pt(size_pt)
        run.font.bold = bold
        run.font.color.rgb = color or self.theme.ink
        run.font.name = en_font
        r_pr = run._r.get_or_add_rPr()
        for tag in ("a:ea", "a:cs"):
            el = r_pr.find(qn(tag))
            if el is None:
                el = OxmlElement(tag)
                r_pr.append(el)
            el.set("typeface", cn_font)

    def add_tb(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        height: float,
        text: str = "",
        size: float = 12.5,
        bold: bool = False,
        color: RGBColor | None = None,
        align=PP_ALIGN.LEFT,
        line_spacing: float = 1.28,
        is_heading: bool | None = None,
        force_serif: bool = False,
    ):
        if is_heading is None:
            is_heading = bold
        tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.02)
        tf.margin_top = tf.margin_bottom = Inches(0.01)
        lines = text.split("\n") if text else [""]
        for idx, line in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            if line:
                r = p.add_run()
                r.text = line
                self.set_font(r, size, bold=bold, color=color, is_heading=is_heading, force_serif=force_serif)
        return tb

    def add_rule(self, slide, left: float, top: float, width: float, thickness_in: float = 0.012, color: RGBColor | None = None):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(thickness_in))
        sh.fill.solid()
        sh.fill.fore_color.rgb = color or self.theme.hairline
        sh.line.fill.background()
        disable_shadow(sh)
        return sh

    def add_vrule(self, slide, left: float, top: float, height: float, thickness_in: float = 0.012, color: RGBColor | None = None):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(thickness_in), Inches(height))
        sh.fill.solid()
        sh.fill.fore_color.rgb = color or self.theme.hairline
        sh.line.fill.background()
        disable_shadow(sh)
        return sh

    def add_soft_rect(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        height: float,
        fill_color: RGBColor | None = None,
        border_color: RGBColor | None = None,
        dashed: bool = False,
    ):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_color or self.theme.bg_band
        if border_color is not None:
            sh.line.color.rgb = border_color
            sh.line.width = Pt(1.0 if dashed else 0.75)
            if dashed:
                sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        else:
            sh.line.fill.background()
        disable_shadow(sh)
        return sh

    def add_pic_fit(self, slide, img_path: Path | str, left: float, top: float, max_w: float, max_h: float):
        img_path = Path(img_path)
        with Image.open(img_path) as im:
            iw, ih = im.size
        aspect = iw / ih
        w, h = max_w, max_w / aspect
        if h > max_h:
            h = max_h
            w = max_h * aspect
        x = left + (max_w - w) / 2.0
        y = top + (max_h - h) / 2.0
        return slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))

    def attach_builds(self, slide, steps, dur_ms: int = 460, auto_first: bool = True, float_delta: float = 0.022) -> None:
        add_smooth_builds(
            slide,
            steps,
            dur_ms=dur_ms,
            auto_first=auto_first,
            float_delta=float_delta,
            animation_mode=self.animation_mode,
        )

    def add_header(
        self,
        slide,
        kicker: str,
        title: str,
        page_no: int,
        total: int | None = None,
        footer_text: str | None = None,
    ) -> None:
        t = self.theme
        tot = total or self.total_slides
        self.set_bg(slide, t.bg_ivory)
        add_slide_transition(slide, kind="fade", spd="fast")
        self.add_tb(slide, 0.72, 0.34, 8.5, 0.28, kicker, size=10.8, bold=True, color=t.primary_deep, is_heading=True)
        self.add_tb(
            slide, 11.4, 0.34, 1.21, 0.28, f"{page_no:02d} / {tot:02d}",
            size=10.4, bold=False, color=t.muted, align=PP_ALIGN.RIGHT, force_serif=True,
        )
        self.add_tb(slide, 0.72, 0.66, 11.89, 0.56, title, size=22.0, bold=True, color=t.ink, is_heading=True)
        self.add_rule(slide, 0.72, 1.30, 11.89, 0.012, t.hairline)
        ft = self.footer_text if footer_text is None else footer_text
        if ft:
            self.add_tb(slide, 0.72, 7.12, 11.89, 0.24, ft, size=9.4, color=t.muted)

    def add_stat_item(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        label: str,
        value: str,
        sub: str = "",
        accent: RGBColor | None = None,
        val_size: float = 30.0,
        top_rule: bool = True,
    ) -> None:
        t = self.theme
        col = accent or t.primary_deep
        if top_rule:
            self.add_rule(slide, left, top, width, 0.012, t.hairline)
            self.add_rule(slide, left, top, 0.42, 0.028, col)
        self.add_tb(slide, left, top + 0.12, width, 0.28, label, size=10.8, bold=True, color=t.muted, is_heading=True)
        self.add_tb(slide, left, top + 0.42, width, 0.68, value, size=val_size, bold=True, color=col, force_serif=True)
        if sub:
            sub_dy = 1.18 if val_size >= 32 else 1.08
            self.add_tb(slide, left, top + sub_dy, width, 0.52, sub, size=10.6, bold=False, color=t.stone, line_spacing=1.25)

    def add_editorial_note(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        heading: str,
        body: str,
        accent: RGBColor | None = None,
        head_size: float = 12.4,
        body_size: float = 11.3,
        with_top_rule: bool = True,
    ) -> None:
        t = self.theme
        col = accent or t.primary_deep
        if with_top_rule:
            self.add_rule(slide, left, top, width, 0.012, t.hairline)
            self.add_rule(slide, left, top, 0.36, 0.026, col)
        y0 = top + (0.14 if with_top_rule else 0.0)
        self.add_tb(slide, left, y0, width, 0.32, heading, size=head_size, bold=True, color=t.ink, is_heading=True)
        self.add_tb(slide, left, y0 + 0.34, width, 1.55, body, size=body_size, bold=False, color=t.stone, line_spacing=1.32)

    def add_callout_box(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        height: float,
        eyebrow: str,
        headline: str,
        body: str,
        accent: RGBColor | None = None,
        fill_color: RGBColor | None = None,
        headline_size: float = 20.0,
    ) -> None:
        t = self.theme
        col = accent or t.primary_deep
        self.add_soft_rect(slide, left, top, width, height, fill_color=fill_color or t.primary_tint)
        self.add_rule(slide, left, top, width, 0.028, col)
        self.add_tb(slide, left + 0.18, top + 0.14, width - 0.36, 0.24, eyebrow, size=10.0, bold=True, color=col, is_heading=True)
        self.add_tb(slide, left + 0.18, top + 0.42, width - 0.36, 0.48, headline, size=headline_size, bold=True, color=t.ink, force_serif=True)
        self.add_tb(slide, left + 0.18, top + 0.96, width - 0.36, height - 1.06, body, size=10.4, color=t.stone, line_spacing=1.28)

    def add_editorial_table(
        self,
        slide,
        left: float,
        top: float,
        width: float,
        height: float,
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        font_size: float = 10.6,
        highlight_rows: set[int] | None = None,
        col_widths: Sequence[float] | None = None,
        left_align_cols: set[int] | None = None,
        highlight_col: int | None = None,
    ):
        """Three-line publication table with zero vertical gridlines and optional highlight column/rows."""
        t = self.theme
        tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
        tbl = tbl_shape.table
        tbl_pr = tbl._tbl.tblPr
        for attr in ("bandRow", "firstRow"):
            if attr in tbl_pr.attrib:
                del tbl_pr.attrib[attr]
        if col_widths:
            for i, cw in enumerate(col_widths):
                tbl.columns[i].width = Inches(cw)
        hi_set = highlight_rows or set()
        la_set = left_align_cols if left_align_cols is not None else {0}

        for c_i, h in enumerate(headers):
            cell = tbl.cell(0, c_i)
            cell.fill.solid()
            is_hc = highlight_col is not None and c_i == highlight_col
            cell.fill.fore_color.rgb = t.primary_tint if is_hc else t.bg_header
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            set_cell_borders(cell, top_hex="141413", bottom_hex="69655D", sz_pt=0.9)
            for li, line in enumerate(h.split("\n")):
                p = cell.text_frame.paragraphs[0] if li == 0 else cell.text_frame.add_paragraph()
                p.alignment = PP_ALIGN.LEFT if c_i in la_set else PP_ALIGN.CENTER
                r = p.add_run()
                r.text = line
                self.set_font(r, font_size, bold=True, color=(t.primary_deep if is_hc else t.ink), is_heading=True)

        n_rows = len(rows)
        for r_i, rdata in enumerate(rows, start=1):
            is_hi = (r_i - 1) in hi_set
            is_last = r_i == n_rows
            for c_i, val in enumerate(rdata):
                cell = tbl.cell(r_i, c_i)
                is_hc = highlight_col is not None and c_i == highlight_col
                cell.fill.solid()
                if is_hi or is_hc:
                    cell.fill.fore_color.rgb = t.primary_tint
                else:
                    cell.fill.fore_color.rgb = t.bg_ivory if r_i % 2 == 1 else t.bg_band
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                set_cell_borders(cell, bottom_hex=("141413" if is_last else "D4D0C4"), sz_pt=(0.9 if is_last else 0.5))
                for li, line in enumerate(val.split("\n")):
                    p = cell.text_frame.paragraphs[0] if li == 0 else cell.text_frame.add_paragraph()
                    p.alignment = PP_ALIGN.LEFT if c_i in la_set else PP_ALIGN.CENTER
                    p.line_spacing = 1.24
                    r = p.add_run()
                    r.text = line
                    self.set_font(
                        r,
                        font_size,
                        bold=(is_hi or is_hc or c_i == 0),
                        color=(t.primary_deep if (is_hi or is_hc) else t.ink),
                        is_heading=(c_i == 0 or is_hc),
                    )
        return tbl_shape

    def add_cover_slide(
        self,
        eyebrow: str,
        title: str,
        subtitle: str,
        stats: Sequence[tuple[str, str, str, RGBColor]],
        author_line: str,
        meta_line: str,
    ):
        """Layout 1: Warm-ivory cover with 4-column hairline stat strip and auto cascade."""
        t = self.theme
        s = self.new_slide()
        self.set_bg(s, t.bg_ivory)
        add_slide_transition(s, kind="fade", spd="fast")

        self.add_rule(s, 0.72, 0.58, 0.65, 0.040, t.primary)
        self.add_tb(s, 0.72, 0.80, 10.5, 0.30, eyebrow, size=11.5, bold=True, color=t.primary_deep, is_heading=True)
        self.add_tb(s, 0.72, 1.28, 11.89, 1.50, title, size=34.0, bold=True, color=t.ink, line_spacing=1.18, is_heading=True)
        self.add_tb(s, 0.72, 2.86, 11.89, 0.42, subtitle, size=13.5, color=t.stone)

        self.add_rule(s, 0.72, 3.55, 11.89, 0.012, t.hairline)
        n_cols = len(stats)
        col_w = 11.89 / max(1, n_cols)
        stat_groups = []
        for i, (lbl, val, sub, col) in enumerate(stats):
            x = 0.72 + i * col_w
            if i > 0:
                self.add_vrule(s, x - 0.16, 3.80, 1.65, 0.010, t.hairline)
            n_c = len(s.shapes)
            self.add_tb(s, x, 3.82, col_w - 0.20, 0.28, lbl, size=10.6, bold=True, color=t.muted, is_heading=True)
            self.add_tb(s, x, 4.18, col_w - 0.20, 0.72, val, size=31.0, bold=True, color=col, force_serif=True)
            self.add_tb(s, x, 5.00, col_w - 0.20, 0.54, sub, size=10.2, color=t.stone, line_spacing=1.28)
            stat_groups.append((track_ids(s, n_c), i * 100))
        self.add_rule(s, 0.72, 5.72, 11.89, 0.012, t.hairline)

        if author_line:
            self.add_tb(s, 0.72, 5.98, 11.89, 0.34, author_line, size=12.0, bold=True, color=t.ink, is_heading=True)
        if meta_line:
            self.add_tb(s, 0.72, 6.38, 11.89, 0.32, meta_line, size=10.8, color=t.stone)

        self.attach_builds(s, [stat_groups], auto_first=True)
        return s

    def add_section_slide(
        self,
        num_str: str,
        title: str,
        subtitle: str,
        toc_items: Sequence[str],
        page_no: int,
        total: int | None = None,
        accent: RGBColor | None = None,
    ):
        """Layout 2: Warm-oat section divider with giant serif ghost numeral and horizontal Push."""
        t = self.theme
        tot = total or self.total_slides
        col = accent or t.primary_deep
        s = self.new_slide()
        self.set_bg(s, t.bg_oat)
        add_slide_transition(s, kind="push", spd="med")

        if self.deck_short_title:
            self.add_tb(s, 0.72, 0.42, 6.0, 0.28, self.deck_short_title, size=10.4, color=t.muted, is_heading=True)
        self.add_tb(
            s, 11.4, 0.42, 1.21, 0.28, f"{page_no:02d} / {tot:02d}",
            size=10.4, color=t.muted, align=PP_ALIGN.RIGHT, force_serif=True,
        )
        self.add_tb(s, 0.68, 1.55, 3.6, 2.4, num_str, size=120, bold=False, color=t.ghost, force_serif=True)

        n1 = len(s.shapes)
        self.add_rule(s, 4.35, 2.30, 0.65, 0.038, col)
        self.add_tb(s, 4.35, 2.55, 8.0, 0.85, title, size=40, bold=True, color=t.ink, is_heading=True)
        self.add_tb(s, 4.35, 3.52, 7.8, 0.55, subtitle, size=15.0, color=t.stone, line_spacing=1.35)
        title_ids = track_ids(s, n1)

        toc_groups = []
        if toc_items:
            self.add_rule(s, 4.35, 4.55, 7.9, 0.012, t.hairline)
            col_w = 7.9 / len(toc_items)
            for i, item in enumerate(toc_items):
                n_c = len(s.shapes)
                x = 4.35 + i * col_w
                self.add_tb(s, x, 4.78, col_w - 0.15, 0.26, f"0{i + 1}", size=10.0, bold=True, color=col, force_serif=True)
                self.add_tb(s, x, 5.04, col_w - 0.12, 0.45, item, size=12.4, bold=False, color=t.ink, is_heading=True)
                toc_groups.append((track_ids(s, n_c), 180 + i * 80))

        self.attach_builds(s, [[(title_ids, 0)] + toc_groups], auto_first=True)
        return s

    def add_closing_slide(
        self,
        pull_quote: str,
        thank_you: str,
        subtitle: str,
        author_line: str,
        links_lines: Sequence[str],
        page_no: int,
        total: int | None = None,
    ):
        """Layout 8 (Closing): Warm-oat pull-quote + centered thank-you & links."""
        t = self.theme
        tot = total or self.total_slides
        s = self.new_slide()
        self.set_bg(s, t.bg_oat)
        add_slide_transition(s, kind="push", spd="med")

        if self.deck_short_title:
            self.add_tb(s, 0.72, 0.42, 6.0, 0.28, self.deck_short_title, size=10.4, color=t.muted, is_heading=True)
        self.add_tb(
            s, 11.4, 0.42, 1.21, 0.28, f"{page_no:02d} / {tot:02d}",
            size=10.4, color=t.muted, align=PP_ALIGN.RIGHT, force_serif=True,
        )

        n0 = len(s.shapes)
        if pull_quote:
            self.add_rule(s, 2.30, 1.45, 8.73, 0.012, t.hairline)
            self.add_tb(
                s, 1.50, 1.68, 10.33, 0.48, pull_quote,
                size=19.0, bold=True, color=t.primary_deep, align=PP_ALIGN.CENTER, is_heading=True,
            )
            self.add_rule(s, 2.30, 2.30, 8.73, 0.012, t.hairline)
        quote_ids = track_ids(s, n0)

        n1 = len(s.shapes)
        self.add_tb(s, 1.50, 3.02, 10.33, 0.85, thank_you, size=38.0, bold=True, color=t.ink, align=PP_ALIGN.CENTER, is_heading=True)
        self.add_rule(s, 6.26, 3.92, 0.80, 0.036, t.primary)
        if subtitle:
            self.add_tb(s, 1.50, 4.16, 10.33, 0.42, subtitle, size=14.5, color=t.stone, align=PP_ALIGN.CENTER)
        thanks_ids = track_ids(s, n1)

        n2 = len(s.shapes)
        self.add_rule(s, 2.00, 4.92, 9.33, 0.012, t.hairline)
        if author_line:
            self.add_tb(s, 1.50, 5.14, 10.33, 0.34, author_line, size=12.0, bold=True, color=t.ink, align=PP_ALIGN.CENTER, is_heading=True)
        y_link = 5.54
        for idx, line in enumerate(links_lines):
            is_last = idx == len(links_lines) - 1
            self.add_tb(
                s, 1.50, y_link, 10.33, 0.32, line,
                size=11.0, bold=is_last, color=(t.secondary_deep if is_last else t.stone),
                align=PP_ALIGN.CENTER, is_heading=is_last,
            )
            y_link += 0.36
        self.add_rule(s, 2.00, max(6.32, y_link + 0.14), 9.33, 0.012, t.hairline)
        info_ids = track_ids(s, n2)

        self.attach_builds(s, [[(quote_ids, 0), (thanks_ids, 180), (info_ids, 320)]], auto_first=True)
        return s

    def save(self, output_path: Path | str) -> Path:
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(out))
        return out


def export_pdf_and_pngs(
    pptx_path: Path | str,
    pdf_path: Path | str,
    preview_dir: Path | str,
    dpi: int = 150,
    lo_profile: str = "/tmp/lo_editorial_deck",
) -> list[Path]:
    """Convert .pptx -> .pdf via headless LibreOffice and render per-slide PNGs via pdftoppm."""
    pptx_p = Path(pptx_path).resolve()
    pdf_p = Path(pdf_path).resolve()
    prev_d = Path(preview_dir).resolve()
    pdf_p.parent.mkdir(parents=True, exist_ok=True)
    prev_d.mkdir(parents=True, exist_ok=True)
    for old in prev_d.glob("slide-*.png"):
        old.unlink()

    env = os.environ.copy()
    env["HOME"] = "/tmp"
    subprocess.run(
        [
            "soffice",
            f"-env:UserInstallation=file://{lo_profile}",
            "--headless",
            "--convert-to",
            "pdf",
            str(pptx_p),
            "--outdir",
            str(pdf_p.parent),
        ],
        env=env,
        check=True,
    )
    generated_pdf = pdf_p.parent / f"{pptx_p.stem}.pdf"
    if generated_pdf != pdf_p and generated_pdf.exists():
        generated_pdf.replace(pdf_p)

    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), str(pdf_p), str(prev_d / "slide")],
        check=True,
    )
    return sorted(prev_d.glob("slide-*.png"))
