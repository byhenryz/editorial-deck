#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate_pptx.py — Automated OOXML Integrity & Back-Navigation Safety Validator.

Verifies every slide in a generated .pptx for:
  1. Valid <p:transition> node on every slide
  2. Zero dangling <p:spTgt spid="..."/> references
  3. Zero duplicate <p:cTn id="..."/> values within any slide
  4. Safe back-navigation when <p:timing> is present:
       - <p:seq> sets prevAc="skipTimed"
       - Zero unconditional <p:cond delay="0"/> traps on direct mainSeq child containers
       - Tables (<p:graphicFrame>) never receive ppt_y motion animations

Usage:
  python scripts/validate_pptx.py path/to/deck.pptx
"""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main"}


def validate_pptx(pptx_path: Path, require_transitions: bool = True) -> tuple[bool, list[str]]:
    if not pptx_path.is_file():
        return False, [f"File not found: {pptx_path}"]

    errors: list[str] = []
    report_lines: list[str] = []

    with zipfile.ZipFile(pptx_path) as zf:
        slides = sorted(
            [n for n in zf.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml")],
            key=lambda s: int(s.rsplit("/slide", 1)[1].split(".")[0]),
        )
        if not slides:
            return False, ["No slide XML files found inside PPTX archive."]

        for idx, sn in enumerate(slides, start=1):
            root = ET.fromstring(zf.read(sn))
            spids = {el.attrib["id"] for el in root.findall(".//p:cNvPr", NS) if "id" in el.attrib}

            # Identify graphicFrame (table/chart) spids
            table_spids = {
                el.attrib["id"]
                for gf in root.findall(".//p:graphicFrame", NS)
                for el in gf.findall("./p:nvGraphicFramePr/p:cNvPr", NS)
                if "id" in el.attrib
            }

            tr = root.find(".//p:transition", NS)
            tr_kind = f"{tr[0].tag.split('}')[-1]}:{tr.attrib.get('spd', '')}" if (tr is not None and len(tr)) else "NONE"
            if require_transitions and tr_kind == "NONE":
                errors.append(f"Slide {idx:02d}: missing <p:transition>.")

            timing = root.find(".//p:timing", NS)
            if timing is None:
                report_lines.append(f"P{idx:02d} | trans={tr_kind:<10} | timing=NONE (transitions_only)")
                continue

            tgt_ids = [el.attrib["spid"] for el in timing.findall(".//p:spTgt", NS) if "spid" in el.attrib]
            missing = sorted({x for x in tgt_ids if x not in spids})
            if missing:
                errors.append(f"Slide {idx:02d}: dangling spid targets in timing: {missing}")

            cids = [el.attrib["id"] for el in timing.findall(".//p:cTn", NS) if "id" in el.attrib]
            dups = len(cids) - len(set(cids))
            if dups:
                errors.append(f"Slide {idx:02d}: {dups} duplicate <p:cTn id> values.")

            seq = timing.find(".//p:seq", NS)
            prev_ac = seq.attrib.get("prevAc", "NONE") if seq is not None else "NONE"
            if seq is not None and prev_ac != "skipTimed":
                errors.append(f"Slide {idx:02d}: <p:seq> missing prevAc='skipTimed' (got '{prev_ac}').")

            # Check mainSeq direct children for unconditional delay="0" trap
            bare_zero_traps = 0
            if seq is not None:
                for cp in seq.findall("./p:cTn/p:childTnLst/p:par", NS):
                    conds = cp.findall("./p:cTn/p:stCondLst/p:cond", NS)
                    for c in conds:
                        if c.attrib.get("delay") == "0" and "evt" not in c.attrib:
                            bare_zero_traps += 1
            if bare_zero_traps:
                errors.append(
                    f"Slide {idx:02d}: {bare_zero_traps} bare <p:cond delay='0'/> trap(s) in mainSeq (breaks Back navigation)."
                )

            # Check that no table receives ppt_y motion
            table_motion = 0
            for anim in timing.findall(".//p:anim", NS):
                attrs = [a.text for a in anim.findall(".//p:attrName", NS)]
                if "ppt_y" in attrs:
                    for tgt in anim.findall(".//p:spTgt", NS):
                        if tgt.attrib.get("spid") in table_spids:
                            table_motion += 1
            if table_motion:
                errors.append(f"Slide {idx:02d}: table graphicFrame has ppt_y motion (use pure fade instead).")

            clicks = len(timing.findall('.//p:cTn[@nodeType="clickEffect"]', NS))
            withs = len(timing.findall('.//p:cTn[@nodeType="withEffect"]', NS))
            report_lines.append(
                f"P{idx:02d} | trans={tr_kind:<10} | prevAc={prev_ac:<9} | clicks={clicks} with={withs:<2} | missing=0 dups=0"
            )

    return len(errors) == 0, report_lines + ([""] + ["ERRORS:"] + [f"  - {e}" for e in errors] if errors else [])


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate editorial-deck PPTX OOXML transitions & animations.")
    parser.add_argument("pptx", type=Path, help="Path to .pptx file")
    parser.add_argument("--no-require-transitions", action="store_true", help="Do not fail if a slide has no transition")
    args = parser.parse_args()

    ok, lines = validate_pptx(args.pptx, require_transitions=not args.no_require_transitions)
    for line in lines:
        print(line)
    print(f"\nResult: {'PASS' if ok else 'FAIL'} ({args.pptx.name})")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
