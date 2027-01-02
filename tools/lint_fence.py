#!/usr/bin/env python3
"""lint_fence.py - mechanical validator for grok-prompt-helper prompt fences (v2.4.6).

Pure Python 3 standard library. Usage:
    python3 tools/lint_fence.py FILE [FILE ...]
    cat FILE | python3 tools/lint_fence.py -

A "prompt fence" is a fenced code block that contains a `Style:` line and at least one
`Camera:` line. Each prompt fence must be preceded by the 4-line Pre-Fence Evidence Header,
printed as plain text (never inside its own code fence).

v2.4.7 boundary checks (hard ERROR, rule PROMPT_FENCE_BOUNDARY):
  - a prompt fence must be closed;
  - `Style:` must be the first non-blank line of a prompt fence and appear exactly once;
  - a fence that opens with `Style:` but has no `Camera:` line (e.g. a dropped second prompt in a
    batch) is an incomplete prompt fence;
  - a fence directly below a plain-text 4-line evidence header is a prompt fence even if it lacks
    `Style:` / `Camera:`.
Image-Edit Mode fences (opening with `Edit the attached image.`) are not prompt fences.

Exit code: 0 = PASS (no errors), 1 = FAIL (one or more errors), 2 = usage / read error.
"""
import re
import sys

RULES = [
    "HEADER_PRESENT",
    "HEADER_INSIDE_FENCE",
    "PANEL_COUNT_MATCH",
    "CAMERA_BEFORE_SCENE",
    "SHOT_VARIETY",
    "SCENE_PURITY",
    "ANCHORED_SCALE",
    "ANGLE_VISIBILITY",
    "CROP_VISIBILITY",
    "DIALOGUE_BEFORE_POSE",
    "LITERAL_PANEL_LABEL",
    "NO_META_INSTRUCTIONS",
    "NO_SPATIAL_LOCK_LABEL",
    "NO_VAGUE_SHORTHAND",
    "CLOTHES_PRESENT_STATE (advisory warning)",
    "CHARACTER_GENDER_CUE (advisory warning)",
    "CHARACTER_DRIFT_MUTATION (advisory warning)",
    "CROP_VISIBILITY_MISMATCH (advisory warning)",
    "NO_NON_VISIBILITY_PLACEHOLDER",
    "NO_VISUAL_HEDGING (advisory warning)",
    "NO_VAGUE_CROWD_COUNT (advisory warning)",
    "CHARACTER_UNDERAGE_AGE",
    "CHARACTER_BARE_ADULT_NO_AGE (advisory warning)",
    "METADATA_INSIDE_FENCE",
    "CHARACTER_METRIC_MATH (advisory warning)",
    "SINGLE_LINE_COMPRESSED_FENCE",
    "CAMERA_SIGHTLINE_MISMATCH (advisory warning)",
    "NON_FRONTAL_MISSING_FACING_ANCHOR (advisory warning)",
    "NEGATIVE_FACING_CUE (advisory warning)",
    "SCENE_HELD_PROP",
    "SCENE_HANDS_DUPLICATE_PROP (advisory warning)",
    "LOWER_BODY_CROP_EXPRESSION",
    "SHARED_SCENE_REMOVED_GARMENT (advisory warning)",
    "OMITTED_FIELD_PRESENT",
    "LITERAL_OMIT_TAG_IN_FENCE",
    "SCENE_BARE_ANATOMY (advisory warning)",
    "HOISTED_CHARACTER_ABOVE_PANELS",
    "PROMPT_FENCE_BOUNDARY",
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
# CROP_VISIBILITY_MISMATCH (advisory WARNING only): lower-body footwear/garments in Clothes: when the same
# panel's Camera: frames above them. Full-body / heads-to-boots / feet crops never trigger it.
CROP_ABOVE_LOWER = re.compile(
    r"(\b(?:close[- ]up\s+)?headshots?\b|\bneck\s+(?:and|&)\s+shoulders\b|\bshoulders[- ]up\b|"
    r"\b(?:chest|waist|bust)[- ]up\b|"
    r"\b(?:head|heads|shoulders?|chest|bust|waist|hips?)\s+to\s+(?:the\s+)?(?:shoulders?|chest|chests|waist|waists|hips?|mid[- ]thighs?|thighs?|knees?)\b)",
    re.I)
LOWER_BODY_ITEM = re.compile(
    r"\b(boots?|shoes?|sneakers|heels|socks?|ankles?|calf|calves|feet|foot|cuffed hem|cuffed hems|cuffs? bunched|bunched cuffs?)\b", re.I)

FRONT_CUE = re.compile(r"(straight[- ]on|front[- ]facing|front view|frontal|facing the (camera|viewer)|face[- ]on|head[- ]on)", re.I)
NOT_FRONT = re.compile(r"(rear|from behind|back view|\bback\b|over[- ]the[- ]shoulder|over[- ]shoulder|three[- ]quarter|3/4|profile|side view|from the side)", re.I)
MEDIUM_SHOT = re.compile(r"\bmedium\b(?![- ](wide|long|close))", re.I)
REPEAT_OK = re.compile(r"\[Repeat justified(?::[^\]]*)?\]", re.I)
LAYOUT_PANELS_RE = re.compile(r"\b(\d+)\s+panels?\b", re.I)
QUOTED_TEXT = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')
VISUAL_FIELDS = ("Camera:", "Scene:", "Character:", "Clothes:", "Hands:", "Expression:", "Pose:", "Location:", "Atmosphere:")
NON_VIS_BRACKET = re.compile(
    r"\[(?:not(?:\s+(?:clearly|fully|completely))?\s+visible|none\s+visible|unclear(?:\s*[\u2014\u2013-]\s*confirm)?)\]", re.I)
NON_VIS_STANDALONE = re.compile(
    r"^(?:none\s+visible|not(?:\s+(?:clearly|fully|completely))?\s+visible|hidden|obscured|out\s+of\s+frame)"
    r"(?:\s+(?:in\s+(?:this\s+)?(?:crop|frame|shot|panel)|from\s+view|by\s+(?:crop|angle|frame)|here))?\.?$", re.I)
NON_VIS_INLINE = re.compile(
    r"\b(?:not(?:\s+(?:clearly|fully|completely))?\s+visible|none\s+visible)\b", re.I)
# v2.4.3: exact bare placeholder values on character fields (Character:/Clothes:/Hands:/Expression:/Pose:).
# Whole-value match only, so prose like "none of the buttons fastened" never false-positives.
CHARACTER_FIELDS = ("Character:", "Clothes:", "Hands:", "Expression:", "Pose:")
BARE_PLACEHOLDER = re.compile(
    r"^(?:none|n\s*/\s*a|na|nil|null|nothing|no\s+one|nobody|absent|not\s+applicable|not\s+shown|"
    r"not\s+(?:clearly\s+|fully\s+|completely\s+)?visible|none\s+visible|not\s+in\s+(?:frame|view|shot)|"
    r"off[- ]screen|offscreen|out\s+of\s+(?:frame|view|shot)|hidden|obscured|[-\u2014\u2013])\.?$", re.I)
# v2.4.7 LOWER_BODY_CROP_EXPRESSION (hard ERROR): a panel whose Camera: frames only the lower body
# cannot show a face, so a non-empty Expression: line in that panel contradicts the crop (Rule 4).
LOWER_BODY_CROP = re.compile(
    r"\b(?:waist[- ]to[- ](?:knees|floor)|waist[- ]down|hips\s+and\s+(?:upper\s+)?thighs|lower\s+legs|"
    r"ankle\s+crop|legs\s+and\s+pooled|knees\s+to\s+floor|feet\s+and\s+ankles)\b", re.I)
UPPER_BODY_IN_CROP = re.compile(r"\b(?:heads?|face|faces|full[- ]body|shoulders?)\b", re.I)
# v2.4.7 SHARED_SCENE_REMOVED_GARMENT (advisory WARNING): a removed garment resting on the floor named in
# the shared page-level Scene: while a panel shows a bare lower body / lowered clothing can bleed the
# fabric back onto bare legs in Grok Imagine.
GARMENT_WORD = (r"(?:bottoms|pants|jeans|skirt|shorts|pajamas?|underwear|panties|shirt|jacket|dress|garment)")
FLOOR_GARMENT = re.compile(
    r"\b" + GARMENT_WORD + r"\b(?:(?!\b" + GARMENT_WORD + r"\b)[^.;]){0,80}?"
    r"\b(?:pooled|lying|(?:in\s+a\s+(?:\w+\s+)?)?heap)\s+on\s+the\s+(?:floor|carpet)\b", re.I)
BARE_OR_LOWERED = re.compile(
    r"\b(?:bare\s+from\s+the\s+waist|lower\s+body\s+bare|bare\s+legs|bare\s+backside|bare\s+butt|"
    r"sliding\s+down|pooled)\b", re.I)
# v2.4.7 OMITTED_FIELD_PRESENT (hard ERROR): a field the evidence header marks "[omit Field:]" for a
# panel (or one named character in it) must not appear in that panel / character block.
OMIT_TAG = re.compile(r"\[\s*omit\s+(Expression|Clothes|Hands|Pose)\s*:?\s*\]", re.I)
OMIT_TAG_ANY = re.compile(r"\[\s*omit\b[^\]]*\]", re.I)
PANEL_REF = re.compile(r"\bP(\d+)\b")
NAME_STOP = {"woman", "women", "man", "men", "adult", "figure", "girl", "boy", "person", "character", "the",
             "young", "old", "lady", "male", "female", "with", "and"}
# v2.4.7 SCENE_BARE_ANATOMY (advisory WARNING): bare-skin coverage descriptions belong in Clothes:, not Scene:.
SCENE_BARE = re.compile(
    r"\b(?:bare\s+(?:skin|legs|hips|thighs|backside|buttocks|butt)|naked\s+(?:backside|butt)|exposed\s+skin)\b", re.I)
VISUAL_HEDGE = re.compile(r"\b([A-Za-z][A-Za-z0-9'-]*)\s+or\s+([A-Za-z][A-Za-z0-9'-]*)\b", re.I)
CROWD_NOUNS = (
    r"people|persons|figures|women|men|females|males|adults|bystanders|onlookers|"
    r"students|soldiers|guards|officers|customers|patrons|passengers|villagers|"
    r"guests|workers|crowd|spectators|diners|commuters|shoppers|pedestrians|"
    r"travelers|members|bodies"
)
VAGUE_CROWD = re.compile(
    rf"\b(multiple|many|several)\b(?:\s+[A-Za-z-]+){{0,3}}\s+\b({CROWD_NOUNS})\b", re.I)
PANELS_RE = re.compile(r"Panels:\s*(\d+)\s*/\s*(\d+)")
MODE_RE = re.compile(r"Mode:\s*(Single-Panel|Multi-Panel)", re.I)


class Finding:
    def __init__(self, level, rule, line, msg):
        self.level, self.rule, self.line, self.msg = level, rule, line, msg


def split_fences(lines):
    """Return list of (open_idx, close_idx, body_lines_with_indices) for fenced blocks.

    An unclosed fence runs to EOF; use split_fences_ex() to learn whether it was closed."""
    return [(o, c, b) for o, c, b, _closed in split_fences_ex(lines)]


def split_fences_ex(lines):
    """Return list of (open_idx, close_idx, body_lines_with_indices, closed) for fenced blocks."""
    fences, i = [], 0
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if m:
            marker = m.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(marker):
                j += 1
            fences.append((i, j, list(range(i + 1, min(j, len(lines)))), j < len(lines)))
            i = j + 1
        else:
            i += 1
    return fences


# v2.4.3 SINGLE_LINE_COMPRESSED_FENCE (hard ERROR): 2+ known field labels on one physical line inside a
# fence means the panel was collapsed into a wall of text. Labels inside double quotes are ignored, so
# quoted dialogue ("Time: 03:00.") or prose colons never trigger it.
COMPRESS_LABELS = ("Camera:", "Scene:", "Character:", "Clothes:", "Hands:", "Expression:", "Dialogue:",
                   "Pose:", "Atmosphere:")
COMPRESS_LABEL_RE = re.compile(
    r"(?<![A-Za-z])(?:" + "|".join(re.escape(l[:-1]) for l in COMPRESS_LABELS) + r"):")
# Any known label (incl. Style:/Location:/Cast:) used to split a collapsed line into field segments.
SEGMENT_LABEL_RE = re.compile(
    r"(?<![A-Za-z])(?:Style|Camera|Scene|Character|Clothes|Hands|Expression|Dialogue|Pose|Location|Atmosphere|"
    r"Bottom caption|Cast):")


def unquoted_mask(s):
    """Return s with every character inside straight or curly double quotes replaced by a space."""
    out, inq, curly = [], False, False
    for ch in s:
        if ch == '"' and not curly:
            inq = not inq
            out.append(" ")
        elif ch == "“":
            curly = True
            out.append(" ")
        elif ch == "”":
            curly = False
            out.append(" ")
        else:
            out.append(" " if (inq or curly) else ch)
    return "".join(out)


def compressed_labels(s):
    return [m.group(0) for m in COMPRESS_LABEL_RE.finditer(unquoted_mask(s))]


def field_segments(s):
    """Split a line into (label, value) segments at known field labels outside quotes.

    A normal one-field line yields one segment; a collapsed line yields several."""
    mask = unquoted_mask(s)
    hits = list(SEGMENT_LABEL_RE.finditer(mask))
    segs = []
    for i, m in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else len(s)
        segs.append((m.group(0), s[m.end():end].strip()))
    return segs


def is_prompt_fence(lines, body):
    has_style = any(lines[k].lstrip().startswith("Style:") for k in body)
    has_cam = any(lines[k].lstrip().startswith("Camera:") for k in body)
    if has_style and not has_cam:
        # v2.4.3: a collapsed fence keeps Camera: mid-line; still treat it as a prompt fence so
        # SINGLE_LINE_COMPRESSED_FENCE (and the other checks) run on it.
        has_cam = any(len(compressed_labels(lines[k])) >= 2 and "Camera:" in compressed_labels(lines[k])
                      for k in body)
    return has_style and has_cam


def header_above(lines, open_idx):
    """Collect the plain-text non-blank lines directly above the fence (stop at a blank line or fence).

    v2.4.7: the 4-line evidence header must be plain text. A header wrapped in its own preceding
    code fence is no longer accepted (the closing fence line stops the scan, leaving an empty block)."""
    k = open_idx - 1
    while k >= 0 and lines[k].strip() == "":
        # allow blank lines between header and fence only if nothing else intervenes
        k -= 1
    block = []
    while k >= 0 and lines[k].strip() != "" and not FENCE_RE.match(lines[k]):
        block.append(k)
        k -= 1
    block.reverse()
    return block


def plain_header_above(lines, open_idx):
    """True when the 4 plain-text lines directly above the fence form a valid evidence header."""
    block = header_above(lines, open_idx)
    if len(block) < 4:
        return False
    tail = block[-4:]
    for idx, lab in zip(tail, ["Mode:", "Beats:", "Shots:", "Omitted"]):
        if not lines[idx].strip().startswith(lab):
            return False
    return "Scales:" in lines[tail[3]]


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


FIELD_LABELS = (
    "Style:", "Camera:", "Scene:", "Character:", "Clothes:", "Hands:", "Expression:", "Dialogue:", "Pose:",
    "Location:", "Atmosphere:", "Bottom caption:", "Spatial lock:", "Cast:",
)
TIER_CUE = re.compile(
    r"^(?:(?:top|middle|mid|bottom|lower|upper|left|right|center|centre|tall|narrow|wide|tiny|small|"
    r"overlapping|inset|splash|diagonal|slanted|full[- ]bleed)\b[^:]*|[^:]*\b(?:tier|panel|inset|strip|wedge|splash)\b[^:]*):$",
    re.I)
PANEL_LABEL = re.compile(r"^(?:panel|insert|inset)\s*\d*\s*[:.\-]|^(?:panel|insert)\b.*:$", re.I)
META = re.compile(
    r"\b(?:make sure|ensure that|do not (?:draw|render|show|include|add|print|write)|don't (?:draw|render|show|include|add|print)|"
    r"please (?:draw|render|generate|make)|note to (?:the )?(?:model|ai|generator)|as an ai|keep in mind|remember to|"
    r"regenerate|the model should|image generator should)\b", re.I)
SPATIAL_LOCK = re.compile(r"^Spatial lock:", re.I)
# CLOTHES_PRESENT_STATE (advisory WARNING only, scoped to Clothes: lines): transition/process wording
# gives Imagine conflicting state priors and can duplicate garments. Static geometry participles
# ("cuffed", "tucked", "folded", "fastened", "bunched", "gathered", "resting", "hanging") are fine.
CLOTHES_PROCESS = re.compile(
    r"\b(?:pulled\s+down|being\s+pulled|just\s+pulled|yanked|sliding\s+down|sliding\s+off|slipped\s+off|pushed\s+aside|"
    r"being\s+unzipped|removing|lowering|now\s+wearing|no\s+longer\s+wearing|from\s+a\s+recent)\b", re.I)
# CHARACTER_GENDER_CUE (advisory WARNING only, scoped to Character: lines): a Character: line needs a
# concrete 18+ age / adult bracket AND a gender cue (e.g., "25-year-old woman", "woman in her mid-20s",
# "18+ man"). "young woman" / "young man" and "mature" alone are NOT adult cues.
ADULT_CUE = re.compile(
    r"(\badults?\b|\b(?:late|mid|early)[- ](?:twenties|thirties|forties|fifties|sixties)\b|"
    r"\b(?:1[89]|[2-9]\d)s\b|\b18\s*\+|\b(?:1[89]|[2-9]\d)\s*[- ]?\s*(?:years?|yrs?)(?:[- ]old)?\b|\b(?:1[89]|[2-9]\d)\s*[- ]?\s*(?:yo|y/o)\b|"
    r"\b(?:middle[- ]aged|older|elderly)\s+(?:adult|woman|man)\b)", re.I)
GENDER_CUE = re.compile(
    r"\b(?:woman|women|man|men|female|male|girl|boy|lady|gentleman|feminine|masculine)\b", re.I)
ADULT_GENDER_PHRASE = re.compile(r"\b(?:adult|middle[- ]aged|older|elderly)\s+(?:woman|man|female|male)\b", re.I)

# v2.4.1 age anchor (scoped to Character: lines).
# CHARACTER_UNDERAGE_AGE (hard ERROR): any numeric age under 18 ("17-year-old", "16 yo", "age 15", "aged 12").
UNDERAGE_AGE = re.compile(
    r"(?:\baged?\s*[:=]?\s*(\d{1,2})\b(?!\s*(?:cm|mm|inch|inches|in)\b)"
    r"|\b(\d{1,2})\s*[- ]?\s*(?:years?|yrs?)(?:\s*[- ]?\s*old)?\b"
    r"|\b(\d{1,2})\s*[- ]?\s*(?:yo|y/o|y\.o\.)\b)", re.I)
# Concrete 18+ age or adult bracket: "18-year-old", "25-year-old", "30s", "early-20s", "mid-20s", "late 20s",
# "in her mid-20s", "18+", "middle-aged", "elderly".
AGE_ANCHOR = re.compile(
    r"(\b18\s*\+"
    r"|\b(?:1[89]|[2-9]\d)\s*[- ]?\s*(?:years?|yrs?)(?:\s*[- ]?\s*old)?\b"
    r"|\b(?:1[89]|[2-9]\d)\s*[- ]?\s*(?:yo|y/o)\b"
    r"|\baged?\s*[:=]?\s*(?:1[89]|[2-9]\d)\b"
    r"|\b(?:(?:early|mid|late)[- ]?)?(?:[2-9]\d)s\b"
    r"|\b(?:early|mid|late)[- ](?:twenties|thirties|forties|fifties|sixties|seventies)\b"
    r"|\b(?:twenties|thirties|forties|fifties|sixties|seventies)\b"
    r"|\bmiddle[- ]aged\b|\belderly\b)", re.I)
BARE_ADULT = re.compile(r"\badults?\b", re.I)
# Ordinary non-human animals are exempt from the human adult/gender cue checks unless a humanoid cue is present
# ("cat girl", "cat-girl", "catgirl", "fox woman", "wolf man", ...).
ANIMAL_NOUN = re.compile(
    r"\b(?:cats?|kittens?|tabby|tabbies|dogs?|puppy|puppies|wolves|wolf|fox|foxes|birds?|owls?|horses?|dragons?|"
    r"rabbits?|bunn(?:y|ies)|bears?|lions?|tigers?|deer|mice|mouse|rats?|snakes?|fish|hawks?|eagles?|crows?|ravens?|"
    r"pandas?|frogs?|toads?|turtles?|pigs?|cows?|sheep|goats?|monkeys?|squirrels?|raccoons?)\b", re.I)
HUMANOID_CUE = re.compile(
    r"(?:\b(?:woman|women|man|men|girl|girls|boy|boys|lady|ladies|gentleman|female|male|person|human|humanoid|anthro)\b"
    r"|(?:cat|dog|wolf|fox|bunny|rabbit|dragon|horse|bird|owl|bear|lion|tiger|mouse|raccoon)[- ]?(?:girl|boy|woman|man|lady)s?\b"
    r"|\b(?:kemonomimi|demi[- ]?human)\b)", re.I)
# v2.4.2 METADATA_INSIDE_FENCE (hard ERROR): Intent: / Aspect ratio: (mode S creative intent anchor) belong
# OUTSIDE the copy-paste fence; inside it, Grok Imagine reads them as image text.
HEADER_INSIDE = re.compile(r"^(Mode|Beats|Shots)\s*:|^Omitted\s*(?:\([^)]*\))?\s*:", re.I)
# v2.4.7: outside-fence operational / planning metadata that must never leak into a prompt fence.
# PRESERVE: / CHANGE: stay legal (remix fences carry them inside, per mode S fence order).
METADATA_INSIDE = re.compile(
    r"^(?:(?:Intent(?:\s+anchor)?|Aspect\s+ratio|Loaded|Assuming|Delivered|Recommended|Quality\s+mode|"
    r"Fix\s+target|Locked|Pages|Kept|Skipped|Locks|Format|Sub-mode|Observed|Hidden/occluded|Inspection|"
    r"Panel\s+count\s*&\s*layout)\s*:|\[(?:Assumed|Suggested\s+dialogue|Advisory)\b)",
    re.I)
# Leading Markdown decoration that can hide a leaked label: list bullets, numbering, quotes, headings,
# bold/italic markers and backticks.
MD_LEAD = re.compile(r"^(?:(?:[-*+>]|#{1,6}|\d+[.)])\s+|[\*_``]+\s*)+")
IMAGE_EDIT_OPEN = re.compile(r"^Edit the attached image\b", re.I)


def strip_md_lead(s):
    """Strip leading Markdown formatting so '**Mode:**', '- Beats:', '> Shots:' match like 'Mode:'."""
    prev = None
    s = s.strip()
    while prev != s:
        prev = s
        s = MD_LEAD.sub("", s).strip()
    return s


def fence_has_camera(lines, body):
    if any(lines[k].lstrip().startswith("Camera:") for k in body):
        return True
    return any(len(compressed_labels(lines[k])) >= 2 and "Camera:" in compressed_labels(lines[k])
               for k in body)


def first_nonblank(lines, body):
    for k in body:
        if lines[k].strip():
            return k
    return None

# v2.4.2 CHARACTER_METRIC_MATH (advisory WARNING, scoped to Character: lines): canon cm/kg/cup math stays
# outside the fence (Step 0); e.g., "168 cm", "55kg".
CHARACTER_METRIC = re.compile(r"\b\d+(?:\.\d+)?\s*(?:cm|kg)\b", re.I)
VAGUE = re.compile(
    r"\b(?:ready|upset|standing normally|final display pose|normal pose|normal expression|neutral pose|"
    r"looking (?:upset|happy|angry|sad)|appropriate(?:ly)? expression)\b", re.I)


# v2.4.4 Camera Sightline & Facing Contract (advisory WARNINGS only).
# REAR_SIGHTLINE: rear / from-behind / back-of-head camera views (sightline mismatch check).
REAR_SIGHTLINE = re.compile(
    r"\b(?:rear|from[- ]behind|back[- ]of[- ](?:the[- ])?head|back of (?:her|his|their|the) head|behind (?:her|him|them)|"
    r"back view|rear[- ]side|rear[- ]three[- ]quarter)\b", re.I)
# NON_FRONTAL_SIGHTLINE: rear views plus side profile and over-the-shoulder (facing anchor check).
NON_FRONTAL_SIGHTLINE = re.compile(
    REAR_SIGHTLINE.pattern[:-len(r")\b")] + r"|side[- ]profile|profile view|over[- ]the[- ]shoulder|over[- ]shoulder|\bOTS)\b", re.I)
OTS_CUE = re.compile(r"over[- ]the[- ]shoulder|over[- ]shoulder|\bOTS\b", re.I)
FRONTAL_FACE_CUE = re.compile(r"\b(?:eyes|brows|eyebrows|lips|mouth|cheeks|smile|smiles|smiling|smirk|smirks|frown|frowns|gaze)\b", re.I)
HEAD_TURN_CUE = re.compile(
    r"(head (?:is )?turned|turning (?:her|his|their) head|turns (?:her|his|their) head|looking back|glancing back|"
    r"looks back|glances back|over (?:her|his|their) (?:near |left |right )?shoulder|in (?:side |three-quarter |3/4 )?profile|"
    r"side profile|three-quarter profile|profile view)", re.I)
FACING_ANCHOR = re.compile(
    r"\b(?:camera|lens|foreground|midground|background|facing away|facing left|facing right|back to|back toward|"
    r"angled toward|angled away|seen from behind|profile|toward (?:the )?viewer|away from (?:the )?viewer)\b", re.I)
# Camera-hidden facial traits that a rear/back-of-head panel may drop from Character: (visibility selection).
HIDDEN_FACE_TRAIT = re.compile(
    r"\b(?:(?:visible|one)\s+)?(?:(?:light|dark|deep|pale|bright|icy|warm)\s+)?"
    r"(?:red|blue|green|brown|amber|golden|gold|violet|purple|hazel|gray|grey|black|silver|pink|teal|crimson|yellow|orange)\s+"
    r"eyes?\b(?:\s+in\s+(?:side\s+|three-quarter\s+)?profile)?|"
    r"\b(?:(?:small|thin|faint|pale|dark)\s+)?(?:scar|scars|mole|freckles|birthmark|beauty mark|face tattoo|facial mark)\b"
    r"(?:\s+(?:across|on|over|under|above|below|beside)\s+(?:the\s+|her\s+|his\s+|their\s+)?(?:left\s+|right\s+)?"
    r"(?:eyebrow|brow|cheek|nose|lip|lips|face|forehead|chin|jaw|eye))?", re.I)


# v2.4.5 NEGATIVE_FACING_CUE (advisory WARNING): negative facing phrasing in Pose: pulls the head toward the lens.
NEGATIVE_FACING_CUE = re.compile(r"\b(?:without|not|never|avoid)\s+facing\b", re.I)


# v2.4.7 SCENE_HELD_PROP (hard ERROR): explicit hand-possession wording inside Scene:.
# Scene: is static unworn/unheld environment, so "held in hand", "gripped in her right hand",
# "held in the raised hand", or "her left hand holding" there duplicates a held prop.
SCENE_HELD_PROP = re.compile(
    r"\b(?:held|gripped|clutched|grasped|carried)\s+in\s+"
    r"(?:(?:her|his|their|a|one|both|the)\s+)?(?:raised\s+|left\s+|right\s+)?(?:left\s+|right\s+)?hands?\b"
    r"|\b(?:her|his|their)\s+(?:left\s+|right\s+)?hands?\s+(?:holding|gripping|clutching|grasping)\b",
    re.I)
# v2.4.7 SCENE_HANDS_DUPLICATE_PROP (advisory WARNING): the same distinctive prop described in both a
# panel's effective Scene: (panel-local override if present, else the shared page-level Scene:) and Hands:.
PROP_QUOTE = re.compile(r'"([^"]{2,40})"|“([^”]{2,40})”')
PROP_WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")
PROP_STOP = {
    "a", "an", "the", "of", "on", "in", "at", "to", "for", "with", "and", "or", "beside", "by", "from",
    "into", "onto", "over", "under", "near", "past", "as", "its", "their", "her", "his", "both", "left",
    "right", "is", "are", "one", "single", "two", "against", "behind", "above", "below", "across", "along",
    "next", "toward", "towards", "between", "around", "through", "up", "down", "off", "out", "each",
}
# Fixed furniture / architectural surfaces: resting contact on these is legitimate, never a duplicate prop.
PROP_SURFACES = {
    "bed", "beds", "chair", "chairs", "table", "tables", "desk", "desks", "edge", "edges", "bench", "benches",
    "workbench", "floor", "wall", "walls", "door", "doors", "doorway", "window", "windows", "windowsill",
    "railing", "rail", "rails", "ledge", "counter", "stool", "stools", "couch", "sofa", "armrest", "armrests",
    "backrest", "slat", "slats", "shelf", "ground", "concrete", "frame", "handle", "surface", "seat",
    "mattress", "pillow", "headboard", "step", "steps", "stairs", "lap", "knee", "knees", "shoulder",
}


PROP_POSSESSION = re.compile(
    r"\b(?:hold|holds|holding|held|grip|grips|gripping|gripped|clutch|clutches|clutching|clutched|"
    r"grasp|grasps|grasping|grasped|carry|carries|carrying|carried|cradle|cradles|cradling|cradled|"
    r"clasp|clasps|clasping|clasped|clench|clenches|clenched|clenching|raise|raises|raised|raising|"
    r"lift|lifts|lifting|lifted|swing|swings|swinging|swung|brandish\w*|wield\w*|in\s+(?:her|his|their)\s+hands?)\b",
    re.I)


def _prop_quotes(text):
    return {(a or b).strip().lower() for a, b in PROP_QUOTE.findall(text)}


def _prop_phrases(text):
    """Distinctive 2-4 word noun phrases (no stopword edges, >=2 content words, head noun not a surface)."""
    phrases = set()
    for clause in re.split(r"[,;:.()]", PROP_QUOTE.sub(" ", text).lower()):
        toks = PROP_WORD.findall(clause)
        for n in (2, 3, 4):
            for i in range(len(toks) - n + 1):
                ng = toks[i:i + n]
                if ng[0] in PROP_STOP or ng[-1] in PROP_STOP:
                    continue
                content = [t for t in ng if t not in PROP_STOP]
                if len(content) < 2 or content[-1] in PROP_SURFACES:
                    continue
                phrases.add(" ".join(ng))
    return phrases


def panel_fields(lines, block):
    """Return [(line_idx, label, value)] for a panel block, splitting collapsed single-line panels."""
    fields = []
    for j in block:
        s = lines[j].strip()
        if not s:
            continue
        segs = field_segments(s)
        if len(segs) >= 2 or (segs and not s.startswith(segs[0][0])):
            fields.extend((j, lab, val) for lab, val in segs)
        elif s.startswith(FIELD_LABELS) or s.startswith(("Dialogue:", "Bottom caption:")):
            lab, val = s.split(":", 1)
            fields.append((j, lab + ":", val.strip()))
    return fields


def character_groups(fields):
    """Group panel fields into per-character dicts keyed by label -> [(line_idx, value)]."""
    groups, cur = [], None
    for j, lab, val in fields:
        if lab == "Character:":
            cur = {"Character:": [(j, val)]}
            groups.append(cur)
        elif cur is not None:
            cur.setdefault(lab, []).append((j, val))
    return groups


def is_rear_sightline(cue):
    # Over-the-shoulder shots look past a foreground shoulder AT the far character's face, so "from behind X"
    # there is not a rear view of the described subject unless the camera is explicitly rear/back-of-head.
    if OTS_CUE.search(cue) and not re.search(r"\brear\b|back[- ]of[- ](?:the[- ])?head", cue, re.I):
        return False
    return bool(REAR_SIGHTLINE.search(cue))


def strip_hidden_face_traits(text):
    t = HIDDEN_FACE_TRAIT.sub("", text)
    t = re.sub(r"\s*,(?:\s*,)+", ",", t)
    t = re.sub(r"\s+", " ", t).strip(" ,;.")
    return t.lower()


def is_field(s):
    return s.startswith(FIELD_LABELS)


def is_pct_cue(s):
    return ("% W" in s or "% H" in s) and not is_field(s)


def is_tier_cue(s):
    return (not is_field(s)) and bool(TIER_CUE.match(s)) and "Reading order" not in s and "|" not in s


def panel_blocks(lines, body):
    """Split a fence body into (preamble_lines, [panel_blocks]).

    The preamble is everything before the first panel (Style:, page-level Scene:/Atmosphere:, layout line).
    A panel starts at a legacy '% W x % H' position cue, a plain-language tier/zone cue ending in ':'
    (e.g. 'Top tier, wide panel:'), or, when the fence has no cues at all, at a Camera: line that follows
    a block that already has one."""
    body = [k for k in body if lines[k].strip()]
    has_cues = any(is_pct_cue(lines[k].strip()) and "Reading order" not in lines[k] for k in body) or \
        any(is_tier_cue(lines[k].strip()) for k in body)
    pre, blocks, cur = [], [], None
    cur_has_cam = False
    for k in body:
        s = lines[k].strip()
        is_cam = s.startswith("Camera:")
        pct = is_pct_cue(s) and "Reading order" not in s and not s.startswith(("Portrait", "Landscape"))
        tier = is_tier_cue(s)
        starts = False
        if has_cues:
            starts = pct or tier
        else:
            starts = is_cam and cur is not None and cur_has_cam
        if starts:
            if cur is not None:
                blocks.append(cur)
            cur, cur_has_cam = [k], False
            if pct or tier:
                continue
        if cur is None:
            if not has_cues and is_cam:
                cur, cur_has_cam = [k], True
                continue
            pre.append(k)
            continue
        cur.append(k)
        if is_cam:
            cur_has_cam = True
    if cur is not None:
        blocks.append(cur)
    return pre, blocks


HOISTED_FIELD_RE = re.compile(r"^(Character|Clothes|Hands|Expression|Pose)\s*:", re.I)
HOISTED_INLINE_RE = re.compile(r"(?<![A-Za-z])(Camera|Character|Clothes|Hands|Expression|Pose):")
HOISTED_LAYOUT_COUNT = re.compile(
    r"\b(?:(?:[2-9]|[1-9]\d+)|two|three|four|five|six|seven|eight|nine|ten)[\s-]+panels?\b", re.I)


def check_hoisted_characters(lines, body, open_idx, out):
    """v2.4.7 HOISTED_CHARACTER_ABOVE_PANELS (hard ERROR, multi-panel pages only)."""
    mode = None
    declared_multi = False
    for idx in header_above(lines, open_idx):
        h = strip_md_lead(lines[idx])
        if h.lower().startswith("mode:"):
            m = MODE_RE.search(h)
            if m:
                mode = m.group(1).lower()
            p = PANELS_RE.search(h)
            if p and int(p.group(1)) >= 2 and p.group(1) == p.group(2):
                declared_multi = True
    if mode == "single-panel":
        return

    events = []  # (line index, position, label)
    layout_multi = False
    cues = 0
    for k in body:
        s = lines[k].strip()
        if not s:
            continue
        clean = strip_md_lead(s)
        fm = HOISTED_FIELD_RE.match(clean)
        is_camera = bool(re.match(r"Camera\s*:", clean, re.I))
        masked = unquoted_mask(s)
        starts_field = bool(fm or is_camera or is_field(clean) or clean.lower().startswith("layout:"))
        if starts_field and len(list(SEGMENT_LABEL_RE.finditer(masked))) >= 2:
            for m in HOISTED_INLINE_RE.finditer(masked):
                events.append((k, m.start(), m.group(1) + ":"))
            for lab, val in field_segments(s):
                val = unquoted_mask(val)
                if lab in ("Style:", "Camera:", "Atmosphere:") and (
                        HOISTED_LAYOUT_COUNT.search(val) and re.search(r"\bReading order\s*:", val, re.I)):
                    layout_multi = True
        elif fm:
            events.append((k, 0, fm.group(1).capitalize() + ":"))
        elif is_camera:
            events.append((k, 0, "Camera:"))

        if not starts_field:
            layout_text = unquoted_mask(clean)
            if HOISTED_LAYOUT_COUNT.search(layout_text):
                layout_multi = True
            elif re.search(r"\bReading order\s*:", layout_text, re.I) and not re.search(
                    r"\b(?:1|one)[\s-]+panel\b", layout_text, re.I):
                layout_multi = True
            if ((is_pct_cue(s) and "Reading order" not in s and "|" not in s
                 and not s.startswith(("Portrait", "Landscape")))
                    or is_tier_cue(s) or PANEL_LABEL.match(clean)):
                cues += 1

    cameras = [e for e in events if e[2] == "Camera:"]
    if not (mode == "multi-panel" or declared_multi or layout_multi or cues >= 2 or len(cameras) >= 2):
        return
    first_camera = (cameras[0][0], cameras[0][1]) if cameras else None
    for k, pos, lab in events:
        if lab == "Camera:":
            continue
        if first_camera is None or (k, pos) < first_camera:
            out.append(Finding("ERROR", "HOISTED_CHARACTER_ABOVE_PANELS", k + 1,
                               lab + " appears above the first panel's Camera: line; character blocks belong inside "
                               "each visible panel, not hoisted above the panels"))


def lint_text(text, name="<stdin>"):
    lines = text.splitlines()
    out = []
    fences = []
    boundary = []  # (line, msg) PROMPT_FENCE_BOUNDARY findings
    all_fences = split_fences_ex(lines)
    has_prompt = any(is_prompt_fence(lines, b) for _o, _c, b, _cl in all_fences)
    for open_idx, close_idx, body, closed in all_fences:
        prompt = is_prompt_fence(lines, body)
        first = first_nonblank(lines, body)
        opens_style = first is not None and strip_md_lead(lines[first]).startswith("Style:")
        image_edit = first is not None and IMAGE_EDIT_OPEN.match(lines[first].strip())
        headed = (not prompt) and (not image_edit) and plain_header_above(lines, open_idx)
        # A Style:-only template fence in a plain doc (e.g. project/visual-bible.md style lock) is not a
        # prompt; flag it only when it follows an evidence header or sits beside a real prompt (batch).
        incomplete = ((not prompt) and (not image_edit) and opens_style and not fence_has_camera(lines, body)
                      and (headed or has_prompt))
        if not (prompt or headed or incomplete):
            if not closed and opens_style:
                boundary.append((open_idx + 1, "unclosed prompt fence; close it with a matching fence line"))
            continue
        if not closed:
            boundary.append((open_idx + 1, "unclosed prompt fence; close it with a matching fence line"))
        if headed and not opens_style:
            boundary.append(((first if first is not None else open_idx) + 1,
                             "fence below the 4-line evidence header is missing Style: as its first line"))
        if incomplete:
            boundary.append((first + 1,
                             "incomplete prompt fence: opens with Style: but has no Camera: line"))
        if prompt or headed:
            fences.append((open_idx, close_idx, body))
    for line, msg in boundary:
        out.append(Finding("ERROR", "PROMPT_FENCE_BOUNDARY", line, msg))
    if not fences:
        out.append(Finding("ERROR", "HEADER_PRESENT", 1, "no prompt fence (Style: + Camera:) found"))
        return out, 0
    for open_idx, close_idx, body in fences:
        style_lines = [k for k in body if strip_md_lead(lines[k]).startswith("Style:")]
        first = first_nonblank(lines, body)
        if style_lines and (first is None or not strip_md_lead(lines[first]).startswith("Style:")):
            out.append(Finding("ERROR", "PROMPT_FENCE_BOUNDARY", (first if first is not None else open_idx) + 1,
                               "prompt fence must start at Style:; its first non-blank line is not Style:"))
        if len(style_lines) > 1:
            out.append(Finding("ERROR", "PROMPT_FENCE_BOUNDARY", style_lines[1] + 1,
                               f"Style: appears {len(style_lines)} times inside one prompt fence; use exactly one Style: line"))
        for k in body:
            labs = compressed_labels(lines[k])
            if len(labs) >= 2:
                out.append(Finding("ERROR", "SINGLE_LINE_COMPRESSED_FENCE", k + 1,
                                   f"{len(labs)} field labels ({', '.join(labs)}) collapsed onto one line; "
                                   f"every field label must start on its own new line"))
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
            hdr_blob = " ".join(h.values())
            after_notes = []
            for nk in range(close_idx + 1, min(len(lines), close_idx + 7)):
                ns = lines[nk].strip()
                if FENCE_RE.match(ns) or ns.startswith("#"):
                    break
                after_notes.append(ns)
            repeat_ok = bool(REPEAT_OK.search(hdr_blob + " " + " ".join(after_notes)))

        pre, blocks = panel_blocks(lines, body)
        multi = actual >= 2
        for pk in pre:
            ps = lines[pk].strip()
            if ps and not is_field(ps):
                ml = LAYOUT_PANELS_RE.search(ps)
                if ml and int(ml.group(1)) != actual:
                    out.append(Finding("ERROR", "PANEL_COUNT_MATCH", pk + 1,
                                       f"layout line declares {ml.group(1)} panel(s) but fence contains {actual} Camera: blocks"))
        page_scene = [k for k in pre if lines[k].strip().startswith("Scene:")]
        if not multi and page_scene:
            # standalone image: Scene: belongs after Camera:
            out.append(Finding("ERROR", "CAMERA_BEFORE_SCENE", page_scene[0] + 1,
                               "panel 1: Scene: appears before Camera:"))
        if multi:
            style_idx = [k for k in pre if lines[k].strip().startswith("Style:")]
            if len(page_scene) > 1:
                out.append(Finding("WARNING", "CAMERA_BEFORE_SCENE", page_scene[1] + 1,
                                   "more than one page-level Scene: line at the top of the page"))
            if page_scene and style_idx and page_scene[0] < style_idx[0]:
                out.append(Finding("WARNING", "CAMERA_BEFORE_SCENE", page_scene[0] + 1,
                                   "page-level Scene: appears before Style:"))
        cams = []  # (panel_no, line_idx, cue)
        if not blocks and any(len(compressed_labels(lines[k])) >= 2 for k in body):
            # v2.4.4: a fully collapsed single-line fence has no line-start Camera:; treat the body as one panel
            # so the advisory sightline checks still run (SINGLE_LINE_COMPRESSED_FENCE reports the collapse).
            blocks = [[k for k in body if lines[k].strip()]]
        for pno, b in enumerate(blocks, 1):
            cam_idx = [k for k in b if lines[k].strip().startswith("Camera:")]
            if not cam_idx:
                cam_idx = [k for k in b if "Camera:" in compressed_labels(lines[k])]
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
            # per-panel field order + wording checks
            # Dialogue: after Pose: is an error only inside the same character block
            # (a later speaker's Dialogue: may legitimately follow the previous character's Pose:).
            pose_seen = None
            for j in b:
                sj = lines[j].strip()
                if sj.startswith("Character:"):
                    pose_seen = None
                if sj.startswith("Pose:") and pose_seen is None:
                    pose_seen = j
                if sj.startswith("Dialogue:") and pose_seen is not None:
                    out.append(Finding("ERROR", "DIALOGUE_BEFORE_POSE", j + 1,
                                       f"panel {pno}: Dialogue: appears after Pose:; place the speaker's Dialogue: right after their Expression: and before Pose:"))
            if cam_idx:
                cue = lines[cam_idx[0]].strip().split("Camera:", 1)[1].strip()
                cams.append((pno, cam_idx[0], cue, b))

        # fence-wide content checks: literal panel labels, meta-instructions, visible Spatial lock, vague shorthand
        for k in body:
            s = lines[k].strip()
            if not s:
                continue
            md = strip_md_lead(s)
            if not is_field(s) and PANEL_LABEL.match(s):
                out.append(Finding("ERROR", "LITERAL_PANEL_LABEL", k + 1,
                                   f"literal panel/insert label '{s}' inside the fence; Imagine prints it as text. Use a plain tier/position cue."))
            hm = HEADER_INSIDE.match(md)
            if hm:
                label = hm.group(0)
                out.append(Finding("ERROR", "HEADER_INSIDE_FENCE", k + 1,
                                   f"evidence header line '{label}' is inside the prompt fence; print the 4-line header as plain text directly above the fence and start the fence at Style:"))
            mm = METADATA_INSIDE.match(md)
            if mm:
                out.append(Finding("ERROR", "METADATA_INSIDE_FENCE", k + 1,
                                   f"'{mm.group(0)}' metadata inside the copy-paste prompt fence; keep outside-fence notes "
                                   f"(Intent:, Aspect ratio:, Loaded:, Delivered:, Fix target:, ...) OUTSIDE the fence"))
            if SPATIAL_LOCK.match(s):
                out.append(Finding("ERROR", "NO_SPATIAL_LOCK_LABEL", k + 1,
                                   "Spatial lock: is a planning label; keep spatial tracking internal and out of the prompt"))
            m = META.search(s)
            if m:
                out.append(Finding("ERROR", "NO_META_INSTRUCTIONS", k + 1,
                                   f"meta-instruction '{m.group(0)}' inside the fence; write visible image content only"))
            if s.startswith(("Expression:", "Pose:")):
                mv = VAGUE.search(s)
                if mv:
                    out.append(Finding("ERROR", "NO_VAGUE_SHORTHAND", k + 1,
                                       f"vague shorthand '{mv.group(0)}'; describe visible facial or body geometry"))
            if s.startswith("Character:"):
                for mk in CHARACTER_METRIC.finditer(s):
                    out.append(Finding("WARNING", "CHARACTER_METRIC_MATH", k + 1,
                                       f"Character: contains measurement '{mk.group(0)}'; keep cm/kg/cup math outside the fence "
                                       f"and describe build in words"))
            if s.startswith("Clothes:"):
                for mc in CLOTHES_PROCESS.finditer(s):
                    out.append(Finding("WARNING", "CLOTHES_PRESENT_STATE", k + 1,
                                       f"Clothes: contains transition/process wording '{mc.group(0)}'; describe the static visible geometry "
                                       f"(where the fabric sits, bunches, or hangs in the frozen instant)"))
            mb = NON_VIS_BRACKET.search(s)
            if mb:
                out.append(Finding("ERROR", "NO_NON_VISIBILITY_PLACEHOLDER", k + 1,
                                   f"non-visibility marker '{mb.group(0)}' inside the fence; omit unseen lines per Rule 4"))
            elif s.startswith(VISUAL_FIELDS) or len(compressed_labels(s)) >= 2:
                if len(compressed_labels(s)) >= 2:
                    segs = field_segments(s)
                else:
                    segs = [(s.split(":", 1)[0] + ":", s.split(":", 1)[1].strip())]
                for lab_key, val in segs:
                    if lab_key not in VISUAL_FIELDS and lab_key != "Dialogue:":
                        continue
                    val_no_quotes = QUOTED_TEXT.sub("", val).strip()
                    flagged = False
                    if lab_key in VISUAL_FIELDS and (NON_VIS_STANDALONE.match(val_no_quotes) or NON_VIS_INLINE.search(val_no_quotes)):
                        flagged = True
                    elif lab_key in CHARACTER_FIELDS and BARE_PLACEHOLDER.match(val_no_quotes):
                        flagged = True
                    if flagged:
                        out.append(Finding("ERROR", "NO_NON_VISIBILITY_PLACEHOLDER", k + 1,
                                           f"non-visibility placeholder in '{lab_key}' ('{val}'); omit the entire line per Rule 4"))
                    if lab_key not in VISUAL_FIELDS:
                        continue
                    for mh in VISUAL_HEDGE.finditer(val_no_quotes):
                        out.append(Finding("WARNING", "NO_VISUAL_HEDGING", k + 1,
                                           f"visual hedging '{mh.group(0)}' in '{lab_key}'; commit to one concrete visual choice inside the fence"))
                    for mvc in VAGUE_CROWD.finditer(val_no_quotes):
                        before = val_no_quotes[max(0, mvc.start() - 12):mvc.start()]
                        if not re.search(r"\d", before):
                            out.append(Finding("WARNING", "NO_VAGUE_CROWD_COUNT", k + 1,
                                               f"vague uncounted crowd phrase '{mvc.group(0)}'; specify a concrete headcount or tight range (e.g., '~10–12 seated adult women')"))

        # v2.4.4 CAMERA_SIGHTLINE_MISMATCH / NON_FRONTAL_MISSING_FACING_ANCHOR (advisory warnings)
        block_of_line = {}
        for pno, k, cue, b in cams:
            fields = panel_fields(lines, b)
            cam_vals = [v for _, lab, v in fields if lab == "Camera:"]
            cue_eff = cam_vals[0] if cam_vals else cue
            groups = character_groups(fields)
            for g in groups:
                for cj, cv in g["Character:"]:
                    block_of_line[cj] = (cue_eff, cv)
            if is_rear_sightline(cue_eff):
                for g in groups:
                    face_hits = []
                    for lab in ("Character:", "Expression:"):
                        for fj, fv in g.get(lab, []):
                            m = FRONTAL_FACE_CUE.search(QUOTED_TEXT.sub("", fv))
                            if m:
                                face_hits.append((fj, lab, m.group(0)))
                    turned = any(HEAD_TURN_CUE.search(v) for lab in ("Pose:", "Expression:") for _, v in g.get(lab, []))
                    if face_hits and not turned:
                        fj, lab, word = face_hits[0]
                        out.append(Finding("WARNING", "CAMERA_SIGHTLINE_MISMATCH", fj + 1,
                                           f"panel {pno} Camera: is a rear/back-of-head view ('{cue_eff}') but {lab} gives frontal face cue "
                                           f"'{word}' with no head-turn/profile cue in Pose:/Expression:; add a head turn "
                                           f"(e.g., 'head turned over her near shoulder in side profile') or drop hidden facial cues"))
            if NON_FRONTAL_SIGHTLINE.search(cue_eff):
                poses = [(j, v) for j, lab, v in fields if lab == "Pose:"]
                targets = poses  # a panel with no Pose: line (e.g., object-only inset) has no figure to orient
                for pj, pv in targets:
                    if not FACING_ANCHOR.search(pv):
                        out.append(Finding("WARNING", "NON_FRONTAL_MISSING_FACING_ANCHOR", pj + 1,
                                           f"panel {pno} Camera: is non-frontal ('{cue_eff}') but Pose: has no camera-relative facing/depth anchor; "
                                           f"state torso facing vs the lens and depth (e.g., 'back and hips angled toward the camera in the foreground')"))

        # v2.4.5 NEGATIVE_FACING_CUE (advisory warning) on every Pose: field
        for k in body:
            for fj, lab, fv in panel_fields(lines, [k]):
                if lab == "Pose:":
                    m = NEGATIVE_FACING_CUE.search(QUOTED_TEXT.sub("", fv))
                    if m:
                        out.append(Finding("WARNING", "NEGATIVE_FACING_CUE", fj + 1,
                                           f"negative facing phrasing '{m.group(0)}' in Pose:; describe the facing positively "
                                           f"(e.g., 'head aligned naturally with spine in left-facing side profile')"))

        # CHARACTER_GENDER_CUE / CHARACTER_DRIFT_MUTATION (advisory warnings)
        seen_chars = {}  # normalized name -> (first Character: text, first line idx)
        char_lines = [(k, lines[k].strip()) for k in body if lines[k].strip().startswith("Character:")]
        for k, s in char_lines:
            text_c = s[len("Character:"):].strip()
            underage = False
            for mu in UNDERAGE_AGE.finditer(text_c):
                num = next(g for g in mu.groups() if g is not None)
                if int(num) < 18:
                    underage = True
                    out.append(Finding("ERROR", "CHARACTER_UNDERAGE_AGE", k + 1,
                                       f"Character: states an under-18 age '{mu.group(0).strip()}'; every depicted character must be 18+"))
            if ANIMAL_NOUN.search(text_c) and not HUMANOID_CUE.search(text_c):
                continue  # ordinary non-human animal: no human adult/gender cue required
            has_age = bool(AGE_ANCHOR.search(text_c))
            if not (ADULT_GENDER_PHRASE.search(text_c) or (ADULT_CUE.search(text_c) and GENDER_CUE.search(text_c))):
                out.append(Finding("WARNING", "CHARACTER_GENDER_CUE", k + 1,
                                   "Character: lacks an explicit 18+ age/adult bracket + gender cue "
                                   "(e.g., '25-year-old woman', 'woman in her mid-20s'); 'young woman'/'mature' alone do not count; "
                                   "restate it so gender/age never drifts, and never use a bare role label"))
            elif not has_age and not underage and BARE_ADULT.search(text_c) \
                    and not re.search(r"\b(?:women|men|people|persons|figures|females|males|adults)\b", text_c, re.I):
                out.append(Finding("WARNING", "CHARACTER_BARE_ADULT_NO_AGE", k + 1,
                                   "Character: uses bare 'adult' without a concrete 18+ age or adult bracket; "
                                   "put the age next to the name (e.g., '25-year-old woman', '18+ woman', or 'woman in her mid-20s')"))
        if multi:
            for k, s in char_lines:
                text_c = re.sub(r"\s+", " ", s[len("Character:"):].strip())
                name = re.split(r"[,:]", text_c, maxsplit=1)[0].strip().lower()
                if not name:
                    continue
                if name not in seen_chars:
                    seen_chars[name] = (text_c, k)
                elif seen_chars[name][0] != text_c:
                    # v2.4.4: dropping camera-hidden facial traits (eye color, facial marks) on a rear/back-of-head
                    # panel is visibility selection, not identity drift.
                    first_c = seen_chars[name][0]
                    if strip_hidden_face_traits(first_c) == strip_hidden_face_traits(text_c):
                        fewer_k = k if len(HIDDEN_FACE_TRAIT.findall(text_c)) < len(HIDDEN_FACE_TRAIT.findall(first_c)) \
                            else seen_chars[name][1]
                        cue_f = block_of_line.get(fewer_k, ("", ""))[0]
                        if is_rear_sightline(cue_f):
                            continue
                    out.append(Finding("WARNING", "CHARACTER_DRIFT_MUTATION", k + 1,
                                       f"Character: for '{name}' differs from its first appearance on line {seen_chars[name][1] + 1}; "
                                       f"copy the Step 0 anchor verbatim into every panel"))

        # SHOT_VARIETY: duplicate Camera: cues are checked on every multi-panel page;
        # the max-1 medium front-facing cap stays scoped to 4-panel pages (Rule 3).
        n_panels = declared if declared is not None else actual
        if actual >= 2:
            seen = {}
            for pno, k, cue, b in cams:
                key = re.sub(r"\s+", " ", cue.lower())
                if key in seen and not repeat_ok:
                    out.append(Finding("ERROR", "SHOT_VARIETY", k + 1,
                                       f"panel {pno}: Camera: cue duplicates panel {seen[key]}"))
                else:
                    seen[key] = pno
        if n_panels == 4 or actual == 4:
            front = [(pno, k) for pno, k, cue, b in cams if is_medium_front(cue)]
            if len(front) > 1 and not repeat_ok:
                for pno, k in front[1:]:
                    out.append(Finding("ERROR", "SHOT_VARIETY", k + 1,
                                       f"{len(front)} medium front-facing / straight-on panels on a 4-panel page (max 1 unless [Repeat justified: ...])"))

        for k in body:
            s = lines[k].strip()
            if s.startswith("Scene:"):
                for m in SCENE_HELD_PROP.finditer(s):
                    out.append(Finding("ERROR", "SCENE_HELD_PROP", k + 1,
                                       f"Scene: describes a held prop ('{m.group(0)}'); a held object belongs ONLY in Hands: "
                                       f"(single-owner rule), so remove it from Scene:"))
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

        # CROP_VISIBILITY_MISMATCH (advisory warning)
        for pno, k, cue, b in cams:
            mc = CROP_ABOVE_LOWER.search(cue)
            if not mc:
                continue
            for j in b:
                sj = lines[j].strip()
                if sj.startswith("Clothes:"):
                    for mf in LOWER_BODY_ITEM.finditer(sj):
                        out.append(Finding("WARNING", "CROP_VISIBILITY_MISMATCH", j + 1,
                                           f"panel {pno} Camera: frames '{mc.group(0)}' but Clothes: mentions lower-body item '{mf.group(0)}' "
                                           f"below that crop; drop it from Clothes: or widen the crop if the beat needs it"))
        # v2.4.7 SCENE_HANDS_DUPLICATE_PROP (advisory): same prop in effective Scene: and Hands:.
        shared_scene = [(k, lines[k].strip()) for k in pre if lines[k].strip().startswith("Scene:")]
        for pno, b in enumerate(blocks, 1):
            fields = panel_fields(lines, b)
            local_scene = [(j, v) for j, lab, v in fields if lab == "Scene:"]
            eff_scene = local_scene if local_scene else shared_scene
            hands = [(j, v) for j, lab, v in fields if lab == "Hands:"]
            if not eff_scene or not hands:
                continue
            scene_text = " , ".join(v for _, v in eff_scene)
            # Only possession clauses in Hands: count; resting contact ("resting flat on the metal case lid") is legitimate.
            hands_text = " , ".join(
                c for _, v in hands for c in re.split(r"[;,.]", v) if PROP_POSSESSION.search(c))
            if not hands_text.strip(" ,"):
                continue
            hits = sorted(_prop_quotes(scene_text) & _prop_quotes(hands_text))
            hits = [f'"{h}"' for h in hits]
            sp, hp = _prop_phrases(scene_text), _prop_phrases(hands_text)
            shared_ph = sorted(sp & hp)
            # keep the longest phrase when a shorter one is contained in it
            shared_ph = [x for x in shared_ph if not any(x != y and x in y for y in shared_ph)]
            # collapse overlapping phrases that share a content word, keeping the longest
            kept = []
            for x in sorted(shared_ph, key=lambda t: (-len(t.split()), t)):
                xs = {t for t in x.split() if t not in PROP_STOP}
                if not any(xs & {t for t in y.split() if t not in PROP_STOP} for y in kept):
                    kept.append(x)
            shared_ph = sorted(kept)
            hits += [f"'{x}'" for x in shared_ph]
            if hits:
                out.append(Finding("WARNING", "SCENE_HANDS_DUPLICATE_PROP", hands[0][0] + 1,
                                   f"panel {pno}: {', '.join(hits)} appears in both Scene: and Hands:; "
                                   f"a held prop belongs ONLY in Hands:, so describe it once there"))

        # v2.4.7 LOWER_BODY_CROP_EXPRESSION (hard ERROR)
        for pno, k, cue, b in cams:
            mc = LOWER_BODY_CROP.search(cue)
            if not mc or UPPER_BODY_IN_CROP.search(cue):
                continue
            for j, lab, val in panel_fields(lines, b):
                if lab == "Expression:" and val.strip():
                    out.append(Finding("ERROR", "LOWER_BODY_CROP_EXPRESSION", j + 1,
                                       f"panel {pno} Camera: frames a lower-body-only crop ('{mc.group(0)}') but the panel has "
                                       f"an Expression: line ('{val[:60]}'); no face is inside that crop, so omit Expression: (Rule 4)"))

        # v2.4.7 SHARED_SCENE_REMOVED_GARMENT (advisory WARNING), multi-panel pages only
        if multi and len(blocks) >= 2:
            panel_bare = []
            for pno, b in enumerate(blocks, 1):
                for j, lab, val in panel_fields(lines, b):
                    if lab in ("Clothes:", "Pose:", "Scene:", "Hands:"):
                        mb = BARE_OR_LOWERED.search(val)
                        if mb:
                            panel_bare.append((pno, mb.group(0)))
                            break
            if panel_bare:
                for k in pre:
                    ps = lines[k].strip()
                    if not ps.startswith("Scene:"):
                        continue
                    mg = FLOOR_GARMENT.search(ps)
                    if mg:
                        pno, word = panel_bare[0]
                        out.append(Finding("WARNING", "SHARED_SCENE_REMOVED_GARMENT", k + 1,
                                           f"shared page Scene: names a removed garment on the floor ('{mg.group(0)}') while "
                                           f"panel {pno} shows bare/lowered lower-body state ('{word}'); move the removed garment "
                                           f"out of the shared Scene: into a panel-local Scene: only on the panel(s) where it must "
                                           f"appear (prevents fabric bleed onto bare legs)"))

        check_hoisted_characters(lines, body, open_idx, out)

        # v2.4.7 LITERAL_OMIT_TAG_IN_FENCE (hard ERROR): "[omit Field:]" is header metadata only.
        for k in body:
            raw = QUOTED_TEXT.sub("", lines[k])
            mt = OMIT_TAG_ANY.search(raw)
            if mt:
                out.append(Finding("ERROR", "LITERAL_OMIT_TAG_IN_FENCE", k + 1,
                                   f"literal header tag '{mt.group(0)}' inside the prompt fence; [omit Field:] tags belong only "
                                   f"in the Omitted: line of the evidence header above the fence"))

        # v2.4.7 SCENE_BARE_ANATOMY (advisory WARNING)
        for k in body:
            st = lines[k].strip()
            if st.startswith("Scene:"):
                mb = SCENE_BARE.search(QUOTED_TEXT.sub("", st))
                if mb:
                    out.append(Finding("WARNING", "SCENE_BARE_ANATOMY", k + 1,
                                       f"Scene: describes bare anatomy ('{mb.group(0)}'); bare-skin coverage belongs in Clothes:, "
                                       f"so remove it from Scene: (prevents skin/fabric confusion in the render)"))

        # v2.4.7 OMITTED_FIELD_PRESENT (hard ERROR)
        if hdr:
            h_map, h_tail = hdr
            om_idx = h_tail[3]
            om_line = lines[om_idx]
            om_body = om_line.split(":", 1)[1] if ":" in om_line else om_line
            om_body = om_body.split("| Scales:")[0]
            clauses = [c for c in re.split(r";", om_body)]
            for clause in clauses:
                for mt in OMIT_TAG.finditer(clause):
                    field = mt.group(1).capitalize() + ":"
                    refs = PANEL_REF.findall(clause[:mt.start()])
                    if refs:
                        pno = int(refs[-1])
                    elif len(blocks) == 1:
                        pno = 1
                    else:
                        continue  # panel-less tag on a multi-panel page: ambiguous, skip
                    if pno < 1 or pno > len(blocks):
                        continue
                    b = blocks[pno - 1]
                    fields = panel_fields(lines, b)
                    groups = character_groups(fields)
                    scope = [(j, v) for j, lab, v in fields if lab == field]
                    who = ""
                    if groups:
                        pre_tag = clause[:mt.start()]
                        pre_tag = PANEL_REF.sub(" ", pre_tag).lower().replace("\u2019", "'")
                        words = set(re.findall(r"[a-z]+", pre_tag))
                        named = []
                        all_tokens = []
                        for g in groups:
                            cname = g["Character:"][0][1].split(",")[0].lower().replace("\u2019", "'")
                            toks = {t for t in re.findall(r"[a-z]+", cname) if len(t) >= 3 and t not in NAME_STOP}
                            all_tokens.append(toks)
                            if toks & words:
                                named.append(g)
                        if len(named) == 1:
                            g = named[0]
                            scope = [(j, v) for j, v in g.get(field, [])]
                            who = f" for {g['Character:'][0][1].split(',')[0].strip()}"
                        elif len(named) == 0:
                            # a possessive or another page character's name that matches no block in this panel -> skip
                            poss = set(re.findall(r"([a-z]+)'s\b", pre_tag)) - NAME_STOP
                            page_char_tokens = set()
                            for pb in blocks:
                                for pg in character_groups(panel_fields(lines, pb)):
                                    pcn = pg["Character:"][0][1].split(",")[0].lower().replace("\u2019", "'")
                                    page_char_tokens |= {t for t in re.findall(r"[a-z]+", pcn) if len(t) >= 3 and t not in NAME_STOP}
                            if poss or (words & page_char_tokens):
                                continue
                        else:
                            continue  # more than one character named: ambiguous, skip
                    for j, v in scope:
                        if v.strip() == "" and field:
                            pass
                        out.append(Finding("ERROR", "OMITTED_FIELD_PRESENT", j + 1,
                                           f"panel {pno}{who}: the evidence header marks '[omit {field}]' for this "
                                           f"{'character' if who else 'panel'}, but the fence still has {'an' if field[0] in 'AEIOU' else 'a'} {field} line; "
                                           f"delete that {field} line"))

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
