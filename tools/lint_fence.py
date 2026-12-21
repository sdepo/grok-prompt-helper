#!/usr/bin/env python3
"""lint_fence.py - mechanical validator for grok-prompt-helper prompt fences (v2.2-candidate).

Pure Python 3 standard library. Usage:
    python3 tools/lint_fence.py FILE [FILE ...]
    cat FILE | python3 tools/lint_fence.py -

A "prompt fence" is a fenced code block that contains a `Style:` line and at least one
`Camera:` line. Each prompt fence must be preceded by the 4-line Pre-Fence Evidence Header.

Exit code: 0 = PASS (no errors), 1 = FAIL (one or more errors), 2 = usage / read error.
"""
import re
import sys

RULES = [
    "HEADER_PRESENT",
    "PANEL_COUNT_MATCH",
    "CAMERA_BEFORE_SCENE",
    "SHOT_VARIETY",
    "SCENE_PURITY",
    "ANCHORED_SCALE",
    "ANGLE_VISIBILITY",
    "CROP_VISIBILITY",
]

FENCE_RE = re.compile(r"^\s*(```|~~~)")
CHECKMARKS = "\u2713\u2714\u2705"

# SCENE_PURITY: narration / elapsed-time wording in Scene:.
# "just" is flagged only in temporal constructions ("just faded", "just opened", "just after",
# "just now"); spatial uses ("just below", "just visible", "just above", "just beside",
# "just inside", "just outside") are allowed.
SCENE_LINT = re.compile(
    r"\b(aftermath|forced|fading|recently|previously|same room|earlier|moments ago)\b", re.I)
JUST_TEMPORAL = re.compile(
    r"\bjust\s+(?:(?:finished|ended|faded|happened|left|stepped|arrived|opened|closed|dropped|stopped|"
    r"started|turned|passed|forced|before|after|now|ago)\b|[a-z]+ed\b)", re.I)
# Spatial uses of "just" that happen to end in "ed" are not temporal.
JUST_SPATIAL_ED = re.compile(r"\bjust\s+(?:placed|positioned|beside|centered|framed|angled)\b", re.I)
INTENSIFIER = re.compile(r"\b(large|huge|massive|giant|tiny|enormous)\b", re.I)
ANCHOR = re.compile(
    r"(\b\d+(\.\d+)?\s*-?\s*(cm|mm|inch|inches|in)\b|\b(cm|inch|inches)\b|-width\b|-sized\b|"
    r"\b(spanning|reaching|across)\b|\b(palm|fist|hand|collar|coin|thumb|forearm|shoulder|waist|head)[- ](width|sized|size|length)\b)",
    re.I)
REAR_LEAK = re.compile(
    r"(upper back|back bow|rear bow|behind (her|his|their) back|back of (?:her|his|their) waist)", re.I)
# CROP_VISIBILITY: explicit upper-body crops in Camera: hide footwear.
UPPER_CROP = re.compile(
    r"((?:head|heads)\s+to\s+(?:the\s+)?(?:waist|waists|chest|chests)|waist[- ]up|chest[- ]up|bust[- ]up|"
    r"tight crop on (?:the )?(?:collar|hands|wrists|shoulder|throat|face))", re.I)
FOOTWEAR = re.compile(r"\b(boots|ankle boots|shoes|heels|sandals|sneakers)\b", re.I)
FRONT_CUE = re.compile(r"(straight[- ]on|front[- ]facing|front view|frontal|facing the (camera|viewer)|face[- ]on|head[- ]on)", re.I)
NOT_FRONT = re.compile(r"(rear|from behind|back view|\bback\b|over[- ]the[- ]shoulder|over[- ]shoulder|three[- ]quarter|3/4|profile|side view|from the side)", re.I)
MEDIUM_SHOT = re.compile(r"\bmedium\b(?![- ](wide|long|close))", re.I)
REPEAT_OK = re.compile(r"\[Repeat justified:[^\]]+\]", re.I)
PANELS_RE = re.compile(r"Panels:\s*(\d+)\s*/\s*(\d+)")
MODE_RE = re.compile(r"Mode:\s*(Single-Panel|Multi-Panel)", re.I)


class Finding:
    def __init__(self, level, rule, line, msg):
        self.level, self.rule, self.line, self.msg = level, rule, line, msg


def split_fences(lines):
    """Return list of (open_idx, close_idx, body_lines_with_indices) for fenced blocks."""
    fences, i = [], 0
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if m:
            marker = m.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(marker):
                j += 1
            fences.append((i, j, list(range(i + 1, min(j, len(lines))))))
            i = j + 1
        else:
            i += 1
    return fences


def is_prompt_fence(lines, body):
    has_style = any(lines[k].lstrip().startswith("Style:") for k in body)
    has_cam = any(lines[k].lstrip().startswith("Camera:") for k in body)
    return has_style and has_cam


def header_above(lines, open_idx):
    """Collect the non-blank lines directly above the fence (stop at a blank line or fence)."""
    k = open_idx - 1
    while k >= 0 and lines[k].strip() == "":
        # allow blank lines between header and fence only if nothing else intervenes
        k -= 1
    block = []
    if k >= 0 and FENCE_RE.match(lines[k]):
        # header may be wrapped in its own text fence: use the lines inside the preceding fence
        j = k - 1
        inner = []
        while j >= 0 and not FENCE_RE.match(lines[j]):
            if lines[j].strip():
                inner.append(j)
            j -= 1
        if j >= 0:
            inner.reverse()
            return inner
        return block
    while k >= 0 and lines[k].strip() != "" and not FENCE_RE.match(lines[k]):
        block.append(k)
        k -= 1
    block.reverse()
    return block


def check_header(lines, open_idx, out):
    block = header_above(lines, open_idx)
    tail = block[-4:] if len(block) >= 4 else block
    labels = ["Mode:", "Beats:", "Shots:", "Omitted"]
    ok = len(block) >= 4
    if ok:
        for idx, lab in zip(tail, labels):
            if not lines[idx].strip().startswith(lab):
                ok = False
        if ok and "Scales:" not in lines[tail[3]]:
            ok = False
    fence_line = open_idx + 1
    if not ok:
        out.append(Finding("ERROR", "HEADER_PRESENT", fence_line,
                           "missing 4-line Pre-Fence Evidence Header (Mode:/Beats:/Shots:/Omitted ... | Scales:) directly above this fence"))
        return None
    for idx in tail:
        if any(c in lines[idx] for c in CHECKMARKS):
            out.append(Finding("ERROR", "HEADER_PRESENT", idx + 1,
                               "checkmarks are not allowed in the evidence header; use falsifiable evidence"))
    return {lab: lines[idx] for lab, idx in zip(labels, tail)}, tail


def panel_blocks(lines, body):
    """Split fence body into panel blocks. A new block starts at a position-cue line that
    follows content, or at a Camera: line when the current block already has one."""
    blocks, cur = [], []
    cur_has_cam = False
    has_cues = any(("% W" in lines[k] or "% H" in lines[k]) and "Reading order" not in lines[k]
                   and not lines[k].strip().startswith(("Style:", "Camera:", "Scene:")) for k in body)
    for k in body:
        s = lines[k].strip()
        if not s:
            continue
        is_cam = s.startswith("Camera:")
        cue = ("% W" in s or "% H" in s) and not s.startswith(("Style:", "Camera:", "Scene:")) and "|" in s or (
            ("% W" in s or "% H" in s) and not s.startswith(("Style:", "Camera:", "Scene:")))
        if cur and ((cue and not s.startswith("Portrait") and not s.startswith("Landscape")) or (is_cam and cur_has_cam and not has_cues)):
            # layout header line (has 'Reading order') is not a panel cue
            if not (cue and "Reading order" in s):
                blocks.append(cur)
                cur, cur_has_cam = [], False
        if cue and "Reading order" in s:
            continue  # layout header
        if cue and not cur:
            cur.append(k)
            continue
        cur.append(k)
        if is_cam:
            cur_has_cam = True
    if cur:
        blocks.append(cur)
    # keep only blocks that contain Camera:/Scene: (drop a leading Style/layout block)
    return [b for b in blocks if any(lines[k].strip().startswith(("Camera:", "Scene:")) for k in b)]


def lint_text(text, name="<stdin>"):
    lines = text.splitlines()
    out = []
    fences = [f for f in split_fences(lines) if is_prompt_fence(lines, f[2])]
    if not fences:
        out.append(Finding("ERROR", "HEADER_PRESENT", 1, "no prompt fence (Style: + Camera:) found"))
        return out, 0
    for open_idx, close_idx, body in fences:
        hdr = check_header(lines, open_idx, out)
        cam_lines = [k for k in body if lines[k].strip().startswith("Camera:")]
        actual = len(cam_lines)
        mode, declared = None, None
        repeat_ok = False
        if hdr:
            h, tail = hdr
            m = MODE_RE.search(h["Mode:"])
            mode = m.group(1).lower() if m else None
            p = PANELS_RE.search(h["Mode:"])
            if p:
                declared = int(p.group(1))
                counted = int(p.group(2))
                if declared != counted:
                    out.append(Finding("ERROR", "PANEL_COUNT_MATCH", tail[0] + 1,
                                       f"header declares Panels: {declared}/{counted}; the two numbers must be equal"))
                if counted != actual:
                    out.append(Finding("ERROR", "PANEL_COUNT_MATCH", tail[0] + 1,
                                       f"header says {counted} Camera: blocks but fence contains {actual}"))
            else:
                out.append(Finding("ERROR", "PANEL_COUNT_MATCH", tail[0] + 1, "header has no 'Panels: N/N' declaration"))
            if declared is not None and declared != actual and (p and int(p.group(2)) == actual):
                out.append(Finding("ERROR", "PANEL_COUNT_MATCH", tail[0] + 1,
                                   f"declared {declared} panels but fence contains {actual} Camera: lines"))
            if mode == "multi-panel" and actual < 2:
                out.append(Finding("ERROR", "PANEL_COUNT_MATCH", open_idx + 1,
                                   f"Mode: Multi-Panel but fence has {actual} Camera: block(s)"))
            if mode == "single-panel" and actual != 1:
                out.append(Finding("ERROR", "PANEL_COUNT_MATCH", open_idx + 1,
                                   f"Mode: Single-Panel but fence has {actual} Camera: lines"))
            if mode is None:
                out.append(Finding("ERROR", "PANEL_COUNT_MATCH", tail[0] + 1,
                                   "Mode: must be Single-Panel or Multi-Panel"))
            repeat_ok = bool(REPEAT_OK.search(lines[tail[0]] + " " + h["Shots:"]))

        blocks = panel_blocks(lines, body)
        cams = []  # (panel_no, line_idx, cue)
        for pno, b in enumerate(blocks, 1):
            cam_idx = [k for k in b if lines[k].strip().startswith("Camera:")]
            scene_idx = [k for k in b if lines[k].strip().startswith("Scene:")]
            if len(cam_idx) > 1:
                out.append(Finding("ERROR", "CAMERA_BEFORE_SCENE", cam_idx[1] + 1,
                                   f"panel {pno}: duplicate Camera: line in the same panel"))
            if not cam_idx:
                ref = scene_idx[0] if scene_idx else b[0]
                out.append(Finding("ERROR", "CAMERA_BEFORE_SCENE", ref + 1, f"panel {pno}: no Camera: line"))
            elif scene_idx and cam_idx[0] > scene_idx[0]:
                out.append(Finding("ERROR", "CAMERA_BEFORE_SCENE", scene_idx[0] + 1,
                                   f"panel {pno}: Scene: appears before Camera:"))
            if len(scene_idx) > 1:
                out.append(Finding("WARNING", "CAMERA_BEFORE_SCENE", scene_idx[1] + 1,
                                   f"panel {pno}: more than one Scene: line"))
            if cam_idx:
                cue = lines[cam_idx[0]].strip()[len("Camera:"):].strip()
                cams.append((pno, cam_idx[0], cue, b))

        # SHOT_VARIETY (4-panel pages)
        n_panels = declared if declared is not None else actual
        if n_panels == 4 or actual == 4:
            seen = {}
            for pno, k, cue, b in cams:
                key = re.sub(r"\s+", " ", cue.lower())
                if key in seen:
                    out.append(Finding("ERROR", "SHOT_VARIETY", k + 1,
                                       f"panel {pno}: Camera: cue duplicates panel {seen[key]}"))
                else:
                    seen[key] = pno
            front = [(pno, k) for pno, k, cue, b in cams if is_medium_front(cue)]
            if len(front) > 1 and not repeat_ok:
                for pno, k in front[1:]:
                    out.append(Finding("ERROR", "SHOT_VARIETY", k + 1,
                                       f"{len(front)} medium front-facing / straight-on panels on a 4-panel page (max 1 unless [Repeat justified: ...])"))

        for k in body:
            s = lines[k].strip()
            if s.startswith("Scene:"):
                for m in SCENE_LINT.finditer(s):
                    out.append(Finding("ERROR", "SCENE_PURITY", k + 1,
                                       f"Scene: contains narration/time wording '{m.group(0)}'"))
                spatial_ed = [m.span() for m in JUST_SPATIAL_ED.finditer(s)]
                for m in JUST_TEMPORAL.finditer(s):
                    if any(a <= m.start() and m.end() <= b for a, b in spatial_ed):
                        continue
                    out.append(Finding("ERROR", "SCENE_PURITY", k + 1,
                                       f"Scene: contains temporal narration wording '{m.group(0)}'"))
            if s.startswith(("Clothes:", "Scene:", "Pose:")):
                for m in INTENSIFIER.finditer(s):
                    if not ANCHOR.search(s):
                        out.append(Finding("ERROR", "ANCHORED_SCALE", k + 1,
                                           f"unanchored size word '{m.group(0)}'; anchor it to a landmark (e.g., collar-width, palm-sized, 2-inch)"))

        for pno, k, cue, b in cams:
            if is_front_view(cue):
                for j in b:
                    sj = lines[j].strip()
                    if sj.startswith("Clothes:"):
                        m = REAR_LEAK.search(sj)
                        if m:
                            out.append(Finding("ERROR", "ANGLE_VISIBILITY", j + 1,
                                               f"panel {pno} is a front/straight-on view but Clothes: mentions rear-only detail '{m.group(0)}'"))

        for pno, k, cue, b in cams:
            mc = UPPER_CROP.search(cue)
            if not mc:
                continue
            for j in b:
                sj = lines[j].strip()
                if sj.startswith("Clothes:"):
                    mf = FOOTWEAR.search(sj)
                    if mf:
                        out.append(Finding("ERROR", "CROP_VISIBILITY", j + 1,
                                           f"panel {pno} Camera: crops at '{mc.group(0)}' but Clothes: mentions cropped-out footwear '{mf.group(0)}'"))
    return out, len(fences)


def is_front_view(cue):
    return bool(FRONT_CUE.search(cue)) and not NOT_FRONT.search(cue)


def is_medium_front(cue):
    if NOT_FRONT.search(cue):
        return False
    if re.search(r"(straight[- ]on|front[- ]facing|front view|frontal|face[- ]on|head[- ]on)", cue, re.I):
        return True
    return bool(MEDIUM_SHOT.search(cue) and re.search(r"\bfront\b", cue, re.I))


def main(argv):
    args = argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 2 if not args else 0
    worst = 0
    for path in args:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except OSError as e:
            print(f"ERROR: cannot read {path}: {e}")
            worst = max(worst, 2)
            continue
        findings, nf = lint_text(text, path)
        errors = [f for f in findings if f.level == "ERROR"]
        warnings = [f for f in findings if f.level == "WARNING"]
        status = "FAIL" if errors else "PASS"
        print(f"{status}: {path} ({nf} prompt fence(s), {len(errors)} error(s), {len(warnings)} warning(s))")
        for f in sorted(findings, key=lambda f: (f.line, f.rule)):
            print(f"  {f.level} line {f.line} [{f.rule}] {f.msg}")
        if not errors:
            print("  checked: " + ", ".join(RULES))
        if errors:
            worst = max(worst, 1)
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv))
