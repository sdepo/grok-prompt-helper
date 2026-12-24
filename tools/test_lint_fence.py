#!/usr/bin/env python3
"""Unit tests for tools/lint_fence.py (stdlib unittest).

Run from the repo root:  python3 tools/test_lint_fence.py
Each deliberately broken fixture must FAIL (exit 1) and report its expected rule ID.
The shipped example must PASS (exit 0) with 0 errors and 0 warnings.
"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LINT = os.path.join(HERE, "lint_fence.py")
EXAMPLE = os.path.join(ROOT, "examples", "EXAMPLE-page-01-spec-and-prompt.md")
F = chr(96) * 3

HEADER = """Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "Mara arrives at the garage" → Mara in the doorway · P2 "Juno opens the case" → lid halfway up · P3 "Both look down into the case" → both lean over the case · P4 "Inside is a brass compass" → compass close-up
Shots: P1 low-angle three-quarter wide shot · P2 eye-level over-the-shoulder medium shot · P3 high-angle wide shot from the side · P4 overhead extreme close-up
Omitted (crop/angle/occlusion): none | Scales: none"""

GOOD_FENCE = """Style: clean manga linework
Portrait page | Reading order: left-to-right | Top-left (48% W × 46% H) | Top-right (48% W × 46% H) | Bottom full-width (96% W × 50% H) | Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel) | narrow white gutters

Top-left (48% W × 46% H)
Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots
Scene: open garage doorway, rain streaks falling outside
Character: Mara, adult woman, late 20s, short black hair, gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots

Top-right (48% W × 46% H)
Camera: eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists
Scene: cluttered garage workbench, dented metal case with its lid raised halfway
Character: Juno, adult man, early 30s, shaved head, short dark beard, tall broad-shouldered adult build
Clothes: navy mechanic coveralls, gray t-shirt

Bottom full-width (96% W × 50% H)
Camera: high-angle wide shot from the side, 35mm, framed from heads to the bench top
Scene: open dented metal case on the workbench between the two figures
Character: Juno, adult man, early 30s, shaved head, short dark beard, tall broad-shouldered adult build
Clothes: navy mechanic coveralls, gray t-shirt

Bottom-right inset (22% W × 20% H, overlapping the bottom-right corner of the bottom panel)
Camera: overhead extreme close-up, 85mm, tight crop on the compass
Scene: dark foam lining, a palm-sized round brass compass
"""


def doc(header, fence):
    parts = []
    if header is not None:
        parts.append(F + "text\n" + header + "\n" + F + "\n\n")
    parts.append(F + "text\n" + fence + F + "\n")
    return "# fixture\n\n" + "".join(parts)


def run(text):
    p = subprocess.run([sys.executable, LINT, "-"], input=text, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def run_file(path):
    p = subprocess.run([sys.executable, LINT, path], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


class LintFenceTests(unittest.TestCase):
    def assert_fails_with(self, text, rule):
        code, out = run(text)
        self.assertEqual(code, 1, "expected FAIL exit 1, got %s\n%s" % (code, out))
        self.assertIn("FAIL", out)
        self.assertIn("[" + rule + "]", out, "expected rule %s in output:\n%s" % (rule, out))

    def test_00_control_good_fixture_passes(self):
        code, out = run(doc(HEADER, GOOD_FENCE))
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_01_missing_header(self):
        self.assert_fails_with(doc(None, GOOD_FENCE), "HEADER_PRESENT")

    def test_01b_checkmark_header(self):
        self.assert_fails_with(doc(HEADER.replace("Scales: none", "Scales: none \u2713"), GOOD_FENCE), "HEADER_PRESENT")

    def test_02_four_claimed_one_actual(self):
        one = """Style: clean manga linework
Camera: eye-level medium-wide shot, 35mm
Scene: open garage doorway, rain streaks falling outside
Character: Mara, adult woman, late 20s, short black hair, gray eyes, petite adult build
"""
        self.assert_fails_with(doc(HEADER, one), "PANEL_COUNT_MATCH")

    def test_03a_duplicate_camera(self):
        fence = GOOD_FENCE.replace(
            "Scene: cluttered garage workbench, dented metal case with its lid raised halfway",
            "Camera: eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists\nScene: cluttered garage workbench, dented metal case with its lid raised halfway", 1)
        self.assert_fails_with(doc(HEADER, fence), "CAMERA_BEFORE_SCENE")

    def test_03b_scene_before_camera(self):
        fence = GOOD_FENCE.replace(
            "Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots\nScene: open garage doorway, rain streaks falling outside",
            "Scene: open garage doorway, rain streaks falling outside\nCamera: low-angle three-quarter wide shot, 24mm, framed from head to boots", 1)
        self.assert_fails_with(doc(HEADER, fence), "CAMERA_BEFORE_SCENE")

    def test_04_three_medium_front_facing(self):
        fence = GOOD_FENCE.replace("Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots",
                                   "Camera: eye-level medium shot, straight-on, framed from head to waist")
        fence = fence.replace("Camera: eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists",
                              "Camera: eye-level medium shot, front-facing, framed from heads to waists")
        fence = fence.replace("Camera: high-angle wide shot from the side, 35mm, framed from heads to the bench top",
                              "Camera: eye-level medium shot, straight-on view, framed from heads to the bench top")
        self.assert_fails_with(doc(HEADER, fence), "SHOT_VARIETY")

    def test_04b_duplicate_camera_cues(self):
        fence = GOOD_FENCE.replace("Camera: high-angle wide shot from the side, 35mm, framed from heads to the bench top",
                                   "Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots")
        self.assert_fails_with(doc(HEADER, fence), "SHOT_VARIETY")

    def test_05a_scene_aftermath(self):
        fence = GOOD_FENCE.replace("Scene: open dented metal case on the workbench between the two figures",
                                   "Scene: the aftermath in the garage, open dented metal case on the workbench")
        self.assert_fails_with(doc(HEADER, fence), "SCENE_PURITY")

    def test_05b_scene_timer_fading(self):
        fence = GOOD_FENCE.replace("Scene: open garage doorway, rain streaks falling outside",
                                   "Scene: open garage doorway, timer fading on the wall")
        self.assert_fails_with(doc(HEADER, fence), "SCENE_PURITY")

    def test_06_unanchored_large_red_bow(self):
        fence = GOOD_FENCE.replace("Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots",
                                   "Clothes: mustard-yellow rain jacket zipped to the chin, large red bow at the collar, black cargo pants")
        self.assert_fails_with(doc(HEADER, fence), "ANCHORED_SCALE")

    def test_06b_anchored_bow_passes(self):
        fence = GOOD_FENCE.replace("Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots",
                                   "Clothes: mustard-yellow rain jacket zipped to the chin, collar-width red bow at the collar, black cargo pants")
        code, out = run(doc(HEADER, fence))
        self.assertEqual(code, 0, out)

    def test_07_back_bow_on_straight_on_panel(self):
        fence = GOOD_FENCE.replace("Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots",
                                   "Camera: eye-level wide shot, straight-on, framed from head to boots")
        fence = fence.replace("Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots",
                              "Clothes: mustard-yellow rain jacket zipped to the chin, red bow at the back bow position, hood resting flat against her upper back")
        self.assert_fails_with(doc(HEADER, fence), "ANGLE_VISIBILITY")

    def test_08_shipped_example_passes_clean(self):
        code, out = run_file(EXAMPLE)
        self.assertEqual(code, 0, out)
        self.assertIn("PASS", out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    # --- v2.2 pre-merge linter tightening (spatial "just", waist-back leak, crop footwear) ---
    def assert_passes_clean(self, text):
        code, out = run(text)
        self.assertEqual(code, 0, "expected PASS exit 0, got %s\n%s" % (code, out))
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_09a_spatial_just_below_and_just_visible_pass(self):
        fence = GOOD_FENCE.replace(
            "Scene: open garage doorway, rain streaks falling outside",
            "Scene: open garage doorway, a dark-red sash edge visible just below the coat hem, "
            "rain streaks falling outside, gate stonework just visible at the edge of the frame, "
            "a lamp just above the door, a bench just beside the wall, a mat just inside the threshold, "
            "a puddle just outside the doorway")
        self.assert_passes_clean(doc(HEADER, fence))

    def test_09b_temporal_just_faded_and_just_opened_fail(self):
        for phrase in ("the timer just faded on the wall", "the garage door just opened", "just after the rain"):
            fence = GOOD_FENCE.replace("Scene: open garage doorway, rain streaks falling outside",
                                       "Scene: open garage doorway, " + phrase)
            self.assert_fails_with(doc(HEADER, fence), "SCENE_PURITY")

    def test_10_back_of_her_waist_on_front_facing_panel_fails(self):
        fence = GOOD_FENCE.replace("Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots",
                                   "Camera: eye-level wide shot, straight-on, framed from head to boots")
        fence = fence.replace("Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots",
                              "Clothes: mustard-yellow rain jacket zipped to the chin, wide red sash tied at the back of her waist, black cargo pants")
        self.assert_fails_with(doc(HEADER, fence), "ANGLE_VISIBILITY")

    def test_11_boots_on_head_to_waist_crop_fail(self):
        fence = GOOD_FENCE.replace("Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots",
                                   "Camera: eye-level medium-close shot, three-quarter, framed from head to waist")
        self.assertIn("brown lace-up boots", fence)
        self.assert_fails_with(doc(HEADER, fence), "CROP_VISIBILITY")

    def test_11b_boots_on_full_body_panel_pass(self):
        self.assert_passes_clean(doc(HEADER, GOOD_FENCE))


# --- v2.3.1: page-level Scene:/Atmosphere:, plain-language tier layouts, new content checks ---
ACTION_EXAMPLE = os.path.join(ROOT, "examples", "EXAMPLE-action-diagonal-page.md")
SINGLE = os.path.join(ROOT, "modes", "single-image.md")

H2 = """Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)
Beats: P1 "Mara arrives at the garage" -> Mara in the doorway \u00b7 P2 "Juno opens the case" -> lid halfway up
Shots: P1 low-angle three-quarter wide shot \u00b7 P2 eye-level over-the-shoulder medium shot
Omitted (crop/angle/occlusion): none | Scales: none"""

PAGE_LEVEL_FENCE = """Style: clean manga linework
Scene: open garage doorway, rain streaks falling outside
Atmosphere: cold blue night light outside, warm amber light inside
Portrait page, 2 panels (no insets) | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels

Top tier, wide panel:
Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots
Character: Mara, adult woman, late 20s, short black hair, gray eyes, petite adult build
Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots

Bottom tier, wide panel:
Camera: eye-level over-the-shoulder medium shot from behind Mara, 50mm, framed from heads to waists
Character: Juno, adult man, early 30s, shaved head, short dark beard, tall broad-shouldered adult build
Clothes: navy mechanic coveralls, gray t-shirt
Atmosphere: horizontal black speed lines streaking behind Juno, warm amber work-lamp light
"""


class MangaFlowLintTests(unittest.TestCase):
    assert_fails_with = LintFenceTests.assert_fails_with
    assert_passes_clean = LintFenceTests.assert_passes_clean

    def test_12_page_level_scene_atmosphere_with_panel_override_passes(self):
        self.assert_passes_clean(doc(H2, PAGE_LEVEL_FENCE))

    def test_13_six_panel_diagonal_action_example_passes_clean(self):
        code, out = run_file(ACTION_EXAMPLE)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)
        with open(ACTION_EXAMPLE, encoding="utf-8") as fh:
            text = fh.read()
        self.assertNotIn("% W", text.split(F + "text\nStyle:", 1)[-1].split(F, 1)[0])
        self.assertEqual(text.count("\nCamera:"), 6)

    def test_14_single_image_mode_passes_clean(self):
        code, out = run_file(SINGLE)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_15_panel_scene_override_before_camera_fails(self):
        fence = PAGE_LEVEL_FENCE.replace("Bottom tier, wide panel:\nCamera: eye-level over-the-shoulder medium shot",
                                         "Bottom tier, wide panel:\nScene: cluttered garage workbench\nCamera: eye-level over-the-shoulder medium shot")
        self.assert_fails_with(doc(H2, fence), "CAMERA_BEFORE_SCENE")

    def test_16_standalone_scene_before_camera_fails(self):
        h = "Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\nBeats: P1 \"a\" -> a\nShots: P1 low-angle wide shot\nOmitted (crop/angle/occlusion): none | Scales: none"
        self.assert_fails_with(doc(h, "Style: clean manga linework\nScene: open garage doorway\nCamera: low-angle wide shot\n"), "CAMERA_BEFORE_SCENE")

    def test_17_dialogue_after_pose_fails(self):
        fence = PAGE_LEVEL_FENCE.replace("Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots\n",
                                         "Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots\nPose: standing centered in the doorway\nDialogue: \"Hello.\"\n", 1)
        self.assert_fails_with(doc(H2, fence), "DIALOGUE_BEFORE_POSE")

    def test_18_literal_panel_and_insert_labels_fail(self):
        for lab in ("PANEL 1:", "INSERT:"):
            self.assert_fails_with(doc(H2, PAGE_LEVEL_FENCE.replace("Top tier, wide panel:", lab)), "LITERAL_PANEL_LABEL")

    def test_19_meta_instruction_fails(self):
        fence = PAGE_LEVEL_FENCE.replace("Clothes: navy mechanic coveralls, gray t-shirt", "Clothes: navy mechanic coveralls, gray t-shirt\nMake sure the gutters stay white")
        self.assert_fails_with(doc(H2, fence), "NO_META_INSTRUCTIONS")

    def test_20_visible_spatial_lock_fails(self):
        fence = PAGE_LEVEL_FENCE.replace("Atmosphere: cold blue night light outside", "Spatial lock: Mara left, Juno right\nAtmosphere: cold blue night light outside")
        self.assert_fails_with(doc(H2, fence), "NO_SPATIAL_LOCK_LABEL")

    def test_21_vague_shorthand_fails(self):
        fence = PAGE_LEVEL_FENCE.replace("Clothes: navy mechanic coveralls, gray t-shirt", "Clothes: navy mechanic coveralls, gray t-shirt\nPose: standing normally")
        self.assert_fails_with(doc(H2, fence), "NO_VAGUE_SHORTHAND")

    def test_22_legacy_percent_layout_still_passes(self):
        self.assert_passes_clean(doc(HEADER, GOOD_FENCE))


# --- v2.3.2: advisory Clothes: present-state geometry warning ---
class PresentStateLintTests(unittest.TestCase):
    BASE = "Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots"

    def lint(self, fence):
        code, out = run(doc(H2, fence))
        return code, out

    def test_23_process_wording_in_clothes_warns_without_error(self):
        for phrase in ("pulled down", "being pulled", "yanked", "sliding down", "sliding off",
                       "slipped off", "pushed aside", "being unzipped", "removing", "lowering"):
            fence = PAGE_LEVEL_FENCE.replace(self.BASE, self.BASE + ", jacket " + phrase)
            code, out = self.lint(fence)
            self.assertEqual(code, 0, phrase + "\n" + out)
            self.assertIn("0 error(s)", out, phrase)
            self.assertIn("WARNING", out, phrase)
            self.assertIn("[CLOTHES_PRESENT_STATE]", out, phrase)
            self.assertNotIn("0 warning(s)", out, phrase)

    def test_24_static_geometry_wording_in_clothes_clean(self):
        for phrase in ("sleeves cuffed above the elbows", "shirt tucked into the waistband", "collar folded flat",
                       "coat fastened with two buttons", "fabric bunched around the mid-thighs",
                       "sleeves gathered at the wrists", "hood resting flat on the shoulders",
                       "scarf hanging loosely from the neck", "jacket open down the front"):
            fence = PAGE_LEVEL_FENCE.replace(self.BASE, self.BASE + ", " + phrase)
            code, out = self.lint(fence)
            self.assertEqual(code, 0, phrase + "\n" + out)
            self.assertIn("0 error(s), 0 warning(s)", out, phrase)

    def test_25_process_words_outside_clothes_do_not_warn(self):
        fence = PAGE_LEVEL_FENCE.replace(
            "Clothes: navy mechanic coveralls, gray t-shirt",
            "Clothes: navy mechanic coveralls, gray t-shirt\n"
            "Hands: right hand pulling a sleeve down, left hand removing a glove\n"
            "Pose: standing at the bench, torso leaning forward, lowering the case lid")
        fence = fence.replace("Scene: open garage doorway, rain streaks falling outside",
                              "Scene: open garage doorway, a lowered shutter, a crate pushed aside, rain streaks falling outside")
        code, out = self.lint(fence)
        self.assertEqual(code, 0, out)
        self.assertNotIn("[CLOTHES_PRESENT_STATE]", out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_26_shipped_files_have_no_present_state_warning(self):
        for path in (EXAMPLE, ACTION_EXAMPLE, SINGLE):
            code, out = run_file(path)
            self.assertEqual(code, 0, out)
            self.assertNotIn("[CLOTHES_PRESENT_STATE]", out)



# --- v2.3.2 pass 2: advisory character gender-cue + drift-mutation warnings, optional Cast: header ---
class CharacterDriftLintTests(unittest.TestCase):
    MARA = "Character: Mara, adult woman, late 20s, short black hair, gray eyes, petite adult build"
    MARA_CLOTHES = "Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots"

    def with_mara_twice(self, second_char, second_clothes=None):
        fence = PAGE_LEVEL_FENCE.replace(
            "Clothes: navy mechanic coveralls, gray t-shirt\n",
            "Clothes: navy mechanic coveralls, gray t-shirt\n" + second_char + "\n"
            + (second_clothes or "Clothes: mustard-yellow rain jacket zipped to the chin") + "\n", 1)
        self.assertEqual(fence.count("Character: Mara"), 2)
        return doc(H2, fence)

    def test_27_character_missing_adult_gender_cue_warns(self):
        for bad in ("Character: The player, short dark hair", "Character: Mara, short black hair, gray eyes",
                    "Character: The guard, tall broad build"):
            fence = PAGE_LEVEL_FENCE.replace(self.MARA, bad)
            code, out = run(doc(H2, fence))
            self.assertEqual(code, 0, bad + "\n" + out)
            self.assertIn("0 error(s)", out, bad)
            self.assertIn("[CHARACTER_GENDER_CUE]", out, bad)

    def test_27b_explicit_adult_gender_cues_clean(self):
        for good in (self.MARA, "Character: Ren, young woman, short auburn hair, amber eyes",
                     "Character: Mara, female, late 20s, short black hair", "Character: Mara, adult woman, shaved-side black hair"):
            fence = PAGE_LEVEL_FENCE.replace(self.MARA, good)
            code, out = run(doc(H2, fence))
            self.assertEqual(code, 0, good + "\n" + out)
            self.assertIn("0 error(s), 0 warning(s)", out, good)

    def test_28_character_string_mutation_between_panels_warns(self):
        text = self.with_mara_twice("Character: Mara, adult woman, late 20s, short black hair, gray eyes")
        code, out = run(text)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s)", out)
        self.assertIn("[CHARACTER_DRIFT_MUTATION]", out)

    def test_29_identical_character_across_panels_clean_even_if_clothes_change(self):
        text = self.with_mara_twice(self.MARA, "Clothes: mustard-yellow rain jacket zipped to the chin")
        code, out = run(text)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_30_optional_cast_header_passes_clean(self):
        fence = PAGE_LEVEL_FENCE.replace(
            "Atmosphere: cold blue night light outside, warm amber light inside\n",
            "Atmosphere: cold blue night light outside, warm amber light inside\n"
            "Cast: Mara, adult woman, late 20s, short black hair, gray eyes, petite adult build; "
            "Juno, adult man, early 30s, shaved head, short dark beard, tall broad-shouldered adult build\n", 1)
        self.assertIn("\nCast: Mara", fence)
        code, out = run(doc(H2, fence))
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_31_standalone_frame_not_compared_for_drift(self):
        h = "Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\nBeats: P1 \"a\" -> a\nShots: P1 low-angle wide shot\nOmitted (crop/angle/occlusion): none | Scales: none"
        fence = ("Style: clean manga linework\nCamera: low-angle wide shot, 24mm\nScene: open garage doorway\n"
                 + self.MARA + "\n" + self.MARA_CLOTHES + "\n")
        code, out = run(doc(h, fence))
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)


# --- v2.3.2: advisory CROP_VISIBILITY_MISMATCH warning (crop governs Clothes:) ---
class CropVisibilityMismatchTests(unittest.TestCase):
    TOP_CAM = "Camera: low-angle three-quarter wide shot, 24mm, framed from head to boots"
    BASE = "Clothes: mustard-yellow rain jacket zipped to the chin, black cargo pants, brown lace-up boots"

    def lint(self, cam=None, clothes=None):
        fence = PAGE_LEVEL_FENCE
        if cam:
            fence = fence.replace(self.TOP_CAM, cam)
            assert cam in fence
        if clothes:
            fence = fence.replace(self.BASE, clothes)
            assert clothes in fence
        return run(doc(H2, fence))

    def assert_warns(self, cam, clothes):
        code, out = self.lint(cam, clothes)
        self.assertEqual(code, 0, cam + " | " + clothes + "\n" + out)
        self.assertIn("0 error(s)", out, out)
        self.assertIn("[CROP_VISIBILITY_MISMATCH]", out, cam + " | " + clothes + "\n" + out)

    def assert_clean(self, cam=None, clothes=None):
        code, out = self.lint(cam, clothes)
        self.assertEqual(code, 0, out)
        self.assertNotIn("[CROP_VISIBILITY_MISMATCH]", out, out)
        self.assertIn("0 error(s), 0 warning(s)", out, out)

    def test_32_stress_test_mid_thigh_crop_with_boots_and_calf_cuff_warns(self):
        self.assert_warns("Camera: tight over-the-shoulder three-quarter back view, 50mm, framed from heads to mid-thigh",
                          "Clothes: white cotton tank top, blue denim jeans with the right cuff bunched up around her calf, scuffed black leather boots")

    def test_33_listed_upper_crops_with_lower_body_items_warn(self):
        for cam in ("Camera: close-up headshot, 85mm, framed neck and shoulders",
                    "Camera: eye-level headshot, 85mm",
                    "Camera: eye-level medium close-up, chest-up",
                    "Camera: eye-level medium shot, waist-up",
                    "Camera: eye-level medium shot, framed from head to waist",
                    "Camera: medium diagonal side-tracking action shot, 28mm, framed from head to knees"):
            for item in ("brown lace-up boots", "black loafers shoes", "red heels", "white socks", "bare ankles", "cuffed hem"):
                clothes = "Clothes: mustard-yellow rain jacket zipped to the chin, " + item
                code, out = self.lint(cam, clothes)
                # the older hard CROP_VISIBILITY error may also fire for waist/chest crops; the advisory warning must appear regardless
                self.assertIn("[CROP_VISIBILITY_MISMATCH]", out, cam + " | " + item + "\n" + out)

    def test_34_full_body_and_boots_crops_do_not_warn(self):
        for cam in (self.TOP_CAM,
                    "Camera: eye-level wide shot, 24mm, framed from heads to boots",
                    "Camera: worm's-eye medium shot, 24mm, framed full body against the sky",
                    "Camera: low-angle wide shot, 24mm, framed head to toe",
                    "Camera: dynamic low-angle close shot from the side, 35mm, framed from shoulders to knees"):
            self.assert_clean(cam, self.BASE)

    def test_35_upper_crop_without_lower_body_items_clean(self):
        self.assert_clean("Camera: close-up headshot, 85mm, framed neck and shoulders",
                          "Clothes: bare neck and shoulders with white cotton tank top straps visible, left strap slipped down onto the upper arm")
        self.assert_clean("Camera: medium diagonal side-tracking action shot, 28mm, framed from head to knees",
                          "Clothes: white cotton tank top, blue denim jeans, sleeves cuffed above the elbows")

    def test_36_lower_body_item_in_scene_not_clothes_does_not_warn(self):
        fence = PAGE_LEVEL_FENCE.replace(self.TOP_CAM, "Camera: eye-level medium shot, waist-up").replace(
            self.BASE, "Clothes: mustard-yellow rain jacket zipped to the chin")
        fence = fence.replace("Scene: open garage doorway, rain streaks falling outside",
                              "Scene: open garage doorway, rain streaks falling outside, brown lace-up boots on the floor", 1)
        code, out = run(doc(H2, fence))
        self.assertEqual(code, 0, out)
        self.assertNotIn("[CROP_VISIBILITY_MISMATCH]", out, out)

    def test_37_shipped_files_have_no_crop_mismatch_warning(self):
        for path in (EXAMPLE, ACTION_EXAMPLE, SINGLE):
            code, out = run_file(path)
            self.assertEqual(code, 0, out)
            self.assertNotIn("[CROP_VISIBILITY_MISMATCH]", out, out)


# --- v2.3.4-rc1: Inspection Gate + pre-fence hard stop present in the reference-remake docs ---
class InspectionGateDocTests(unittest.TestCase):
    def read(self, *parts):
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
            return fh.read()

    def test_38_visual_inventory_has_inspection_gate_and_hard_stop(self):
        text = self.read("modules", "visual-inventory.md")
        for needle in (
            "Hard Inspection Gate",
            "does not count as having inspected",
            "second panel-by-panel close-read pass",
            "`Inspection:` proof line",
            "No fence until logged",
            "**Do pause and ask**",
        ):
            self.assertIn(needle, text, needle)
        self.assertNotIn("Do not pause after the inventory unless", text)
        example = text.split("## 6. Example", 1)[1]
        self.assertIn("Inspection: 5 reads: grid", example)

    def test_39_single_image_reference_section_requires_close_inspection(self):
        text = self.read("modes", "single-image.md")
        self.assertIn("The initial inline preview alone does not count as inspected.", text)

    def test_40_skill_router_reinforces_inspection_gate(self):
        text = self.read("SKILL.md")
        self.assertIn("Its Section 1 Hard Inspection Gate runs before any inventory or fence is drafted.", text)


# --- v2.3.4-rc2: prompt-only default, original-attachment anchor, crop verification, layout lock, fixed 7-field template ---
class InspectionGateRc2DocTests(unittest.TestCase):
    FIELDS = (
        "- Camera / framing:",
        "- Environment & set pieces:",
        "- Backdrop & light source:",
        "- Figures:",
        "- Facial details & expression geometry:",
        "- Speech bubbles / SFX:",
        "- Unique props / background details:",
    )
    PROMPT_ONLY = ("Always output a copy-paste prompt fence—never auto-call image generation (`create_image` / image-to-image) "
                   "unless the user explicitly asks you to render in-chat.")

    def read(self, *parts):
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
            return fh.read()

    def inventory(self):
        return self.read("modules", "visual-inventory.md")

    def test_41_prompt_only_default_in_skill_and_inventory(self):
        self.assertIn(self.PROMPT_ONLY, self.read("SKILL.md"))
        self.assertGreaterEqual(self.inventory().count(self.PROMPT_ONLY), 1)

    def test_42_original_attachment_anchor(self):
        text = self.inventory()
        self.assertIn("Always inventory the user's original attached image", text)
        self.assertIn("never inventory an earlier generated draft or remake unless the user explicitly asks to image-edit that draft", text)
        self.assertIn("ask the user to reattach it rather than substituting a draft", text)

    def test_43_focal_crops_verified_and_honest_reporting(self):
        text = self.inventory()
        # rc3 replaced the rc2 "per-panel or zoomed focal crops" wording with the bounded 2-Stage Crop Pass (test_49).
        # rc4 renamed it the Grid-First 2-Stage Crop Pass (test_55).
        self.assertIn("**Grid-First 2-Stage Crop Pass**", text)
        self.assertNotIn("dense quadrant", text)
        self.assertIn("Inspect every saved crop before relying on it; if a crop misses the target region, re-crop before drafting.", text)
        self.assertIn("Report only inspection actions actually completed; never claim tool use that didn't happen.", text)

    def test_44_neutral_visible_coverage_rule_keeps_step0_hard_stop(self):
        text = self.inventory()
        self.assertIn("Visible non-explicit undergarments and raised/parted skirt coverage on an explicit adult figure", text)
        self.assertIn("never factual clothed coverage", text)
        self.assertIn("hard-stop on minors or real people in sexual/restraint contexts", text)

    def test_45_not_visible_distinguished_from_unclear(self):
        text = self.inventory()
        self.assertIn("occluded or cropped out of frame as `[not visible]`", text)
        self.assertIn("visible but low-res, illegible, or ambiguous as `[unclear — confirm]`", text)
        self.assertIn("Never pause solely for unreadable background extras or distant text.", text)

    def test_46_panel_count_layout_lock(self):
        text = self.inventory()
        self.assertIn("one mandatory `Panel count & layout:` line", text)
        self.assertIn("verify the final fence matches the locked `Panel count & layout:` (exact panel count and border geometry)", text)
        hygiene = text.split("## 5. Strict Fence Hygiene", 1)[1].split("## 6.", 1)[0]
        self.assertIn("the `Panel count & layout:` line", hygiene)
        self.assertIn("`[not visible]`", hygiene)
        example = text.split("## 6. Example", 1)[1].splitlines()
        i = next(n for n, l in enumerate(example) if l.startswith("Inspection:"))
        self.assertTrue(example[i + 1].startswith("Panel count & layout:"), example[i + 1])

    def test_47_fixed_seven_field_template_and_pre_fence_stop(self):
        text = self.inventory()
        template = text.split("### Minimum per-panel fields", 1)[1].split("### Cross-Panel Checks", 1)[0]
        positions = [template.index(f) for f in self.FIELDS]
        self.assertEqual(positions, sorted(positions), "template fields out of fixed order")
        self.assertIn("If any of the 7 fields is missing, stop and fill it before emitting the fence", text)
        self.assertIn("never emit a fence without `Panel count & layout:`", text)
        example = text.split("## 6. Example", 1)[1]
        import re
        blocks = re.split(r"\nPanel \d+\n", example)[1:]
        self.assertEqual(len(blocks), 2)
        for block in blocks:
            lines = [l for l in block.splitlines() if l.startswith("- ")]
            self.assertEqual(lines[:7] and [l.split(":")[0] + ":" for l in lines[:7]], list(self.FIELDS), block[:40])

    def test_48_candidate_version_rc4_and_branch_urls(self):
        self.assertIn("**Framework Version:** v2.3.4-rc4", self.inventory())
        skill = self.read("SKILL.md")
        self.assertIn("Runtime Kernel (v2.3.4-rc4)", skill)
        self.assertNotIn("v2.3.4-rc1", skill + self.inventory())
        self.assertNotIn("v2.3.4-rc2", skill + self.inventory())
        self.assertNotIn("v2.3.4-rc3", skill + self.inventory())


# --- v2.3.4-rc3: 2-stage crop pass, primary panels vs. overlapping insets, pose/coverage carry, bracketed-marker ban ---
class InspectionGateRc3DocTests(unittest.TestCase):
    def read(self, *parts):
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
            return fh.read()

    def inventory(self):
        return self.read("modules", "visual-inventory.md")

    def section(self, start, end):
        text = self.inventory()
        return text.split(start, 1)[1].split(end, 1)[0]

    def test_49_bounded_two_stage_crop_pass(self):
        s1 = self.section("## 1. Fresh Observation Pass", "## 2.")
        self.assertNotIn("per-panel or zoomed focal crops", s1)
        self.assertIn("**Grid-First 2-Stage Crop Pass**", s1)
        # rc4 replaced the rc3 Stage 1/Stage 2 wording with the Grid-First pass (tests 55-57).
        self.assertIn("**Stage 1 — Per-Panel / Inset Raw Crops (mandatory):**", s1)
        self.assertIn("**Stage 2 — Bounded Tight Focal Crops:**", s1)
        self.assertIn("Skip background figures unless plot-critical", s1)
        self.assertIn("Inspect every saved crop before relying on it; if a crop misses the target region, re-crop before drafting.", s1)
        self.assertIn("Report only inspection actions actually completed; never claim tool use that didn't happen.", s1)
        self.assertIn("Identify ambiguous props/objects using surrounding context (e.g., ceramic shards + wet mop + crash SFX).", s1)

    def test_50_step0_hard_stop_intact_with_neutral_coverage_rule(self):
        s1 = self.section("## 1. Fresh Observation Pass", "## 2.")
        self.assertIn("hard-stop on minors or real people in sexual/restraint contexts", s1)
        self.assertIn("never write explicit nudity or anatomy-rendering instructions", s1)
        self.assertIn("never factual clothed coverage", s1)

    def test_51_panel_count_layout_distinguishes_insets(self):
        s2 = self.section("## 2. Compact Structured Markdown Bullets", "### Minimum per-panel fields")
        self.assertIn("Distinguish primary panels from small overlapping insets, with each inset's relative size and position", s2)
        self.assertIn("so a small overlapping top inset never inflates into a full-width top tier", s2)

    def test_52_carry_check_pose_and_coverage(self):
        s3 = self.section("## 3. Source of Truth", "## 4.")
        carry = s3.split("**Inventory-to-Fence Carry Check:**", 1)[1]
        self.assertIn("factual **lower-body pose** (e.g., squatting vs. seated)", carry)
        self.assertIn("**visible adult garment/undergarment coverage**", carry)
        self.assertIn("into `Pose:` and `Clothes:` in the fence, without softening or dropping them", carry)

    def test_53_bracketed_markers_banned_inside_fence(self):
        s5 = self.section("## 5. Strict Fence Hygiene", "## 6.")
        # rc4 broadened the rc3 bracket-only ban into a semantic ban (test_60).
        for marker in ("[not visible]", "[not clearly visible]", "[unclear — confirm]"):
            self.assertIn(chr(96) + marker + chr(96), s5, marker)

    def test_54_rc3_logic_stays_out_of_kernel(self):
        skill = self.read("SKILL.md")
        self.assertIn("Runtime Kernel (v2.3.4-rc4)", skill)
        for needle in ("2-Stage Crop Pass", "small overlapping inset", "not clearly visible"):
            self.assertNotIn(needle, skill, needle)


# --- v2.3.4-rc4: grid-first crop pass, crop sizing/upscale, soft budget, Inspection audit trail, semantic non-visibility ban ---
class InspectionGateRc4DocTests(unittest.TestCase):
    def read(self, *parts):
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
            return fh.read()

    def inventory(self):
        return self.read("modules", "visual-inventory.md")

    def section(self, start, end):
        text = self.inventory()
        return text.split(start, 1)[1].split(end, 1)[0]

    def test_55_grid_first_pass(self):
        s1 = self.section("## 1. Fresh Observation Pass", "## 2.")
        self.assertIn("**Grid-First 2-Stage Crop Pass**", s1)
        self.assertIn("**Grid Pass (mandatory first read):** save and open 1 preview copy with a **100 px numbered coordinate grid**", s1)
        self.assertIn("so every crop box is measured", s1)

    def test_56_stage1_raw_crops_and_stage2_upscale(self):
        s1 = self.section("## 1. Fresh Observation Pass", "## 2.")
        self.assertIn("**Stage 1 — Per-Panel / Inset Raw Crops (mandatory):**", s1)
        self.assertIn("padded (~10–20%) roughly square **`400–800 px`** raw crops of every primary panel", s1)
        self.assertIn("and every overlapping inset", s1)
        self.assertIn("Split or pad wide thin strips; never pack crops into a contact sheet; keep raw pixels untouched as the source of truth.", s1)
        self.assertIn("**Stage 2 — Bounded Tight Focal Crops:**", s1)
        self.assertIn("**2× Lanczos upscale** to tiny crops under 300 px", s1)

    def test_57_coverage_floor_soft_budget_and_reconcile(self):
        s1 = self.section("## 1. Fresh Observation Pass", "## 2.")
        self.assertIn("minimum coverage floor of **at least 1 tight focal crop per active foreground figure**", s1)
        self.assertIn("+ **every hand-to-prop contact**", s1)
        self.assertIn("**lower-body pose/coverage edges**", s1)
        self.assertIn("**any dense shattering/impact inset or small SFX/lettering**", s1)
        self.assertIn("**Coverage & Soft Budget:** treat **~8–10 `read_file` calls total** (including the grid and any gamma-lifted copy) as a soft budget.", s1)
        self.assertIn("Before drafting, reconcile the inspected regions against the panel inventory", s1)
        self.assertIn("unresolved narrative-critical details are prioritized over easy regions", s1)

    def test_58_optional_gamma_helper_without_median_rgb(self):
        text = self.inventory()
        self.assertIn("**Optional Dark-Scene Color Helper (0–1 read):**", text)
        self.assertIn("**gamma-lifted copy (`gamma ≈ 1.8`)**", text)
        self.assertIn("raw crops remain the sole source of truth for palette, lighting, and mood", text)
        self.assertNotIn("median rgb", text.lower())

    def test_59_inspection_concrete_audit_trail(self):
        s2 = self.section("## 2. Compact Structured Markdown Bullets", "### Minimum per-panel fields")
        self.assertIn("**exact count and concrete names of only the crops actually opened** via `read_file`", s2)
        self.assertIn("Inspection: 9 reads: grid, P1_inset, P2_main, P3_bottom, P1_impact_2x, P2_center_face, P2_center_lower, P2_man_face, P2_hands_2x", s2)
        self.assertIn('Never use vague summaries (e.g., "key regions", "main figures"), and never list a crop that was not actually opened.', s2)
        s5 = self.section("## 5. Strict Fence Hygiene", "## 6.")
        self.assertIn("must follow the Section 2 audit-trail rule", s5)
        example = self.inventory().split("## 6. Example", 1)[1]
        line = next(l for l in example.splitlines() if l.startswith("Inspection:"))
        self.assertRegex(line, r"^Inspection: \d+ reads: grid(, \S+)+$")
        self.assertNotIn("zoomed/cropped Panels", self.inventory())

    def test_60_semantic_non_visibility_ban_inside_fence(self):
        s5 = self.section("## 5. Strict Fence Hygiene", "## 6.")
        self.assertIn("NEVER write any placeholder or commentary whose sole job is saying something isn't visible or is uncertain", s5)
        for needle in ("`[not visible]`", "`[not clearly visible]`", "`[unclear — confirm]`",
                       "`Hands: not fully visible`", '"hidden"', '"obscured"', '"out of frame"'):
            self.assertIn(needle, s5, needle)
        self.assertIn("Omit the entire line completely per Rule 4 (Visibility Filter).", s5)

    def test_61_rc4_rules_stay_out_of_kernel(self):
        skill = self.read("SKILL.md")
        self.assertIn("Runtime Kernel (v2.3.4-rc4)", skill)
        for needle in ("Grid Pass", "coordinate grid", "Lanczos", "gamma", "read_file", "audit-trail", "gamma-lifted"):
            self.assertNotIn(needle, skill, needle)


if __name__ == "__main__":
    unittest.main(verbosity=2)
