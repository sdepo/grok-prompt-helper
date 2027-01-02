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
        parts.append(header + "\n\n")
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
            "Pose: standing at the bench facing the camera, torso leaning forward, lowering the case lid")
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
        for good in (self.MARA, "Character: Ren, woman in her mid-20s, short auburn hair, amber eyes",
                     "Character: Mara, female, late 20s, short black hair", "Character: Mara, 25-year-old woman, shaved-side black hair",
                     "Character: Mara, 18+ woman, short black hair"):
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
                    "Camera: low-angle wide shot, 24mm, framed head to toe"):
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


if HERE not in sys.path:
    sys.path.insert(0, HERE)
import lint_fence as lint


# --- v2.4.0: Consolidated linter tests (Repeat justified, non-visibility, A-or-B hedging, vague crowds, panel count) ---
class V240ConsolidationLintTests(unittest.TestCase):
    def test_62_repeat_justified_allows_duplicate_camera_cues(self):
        doc = """
Mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)
Beats: P1 "quiet beat" -> seated · P2 "double take" -> startled · P3 "still staring" -> frozen · P4 "pull back" -> wide room
Shots: P1 medium straight-on shot, heads to waist · P2 medium straight-on shot, heads to waist [Repeat justified: comedic double-take] · P3 low-angle three-quarter medium-wide · P4 high-angle wide establishing
Omitted (crop/angle/occlusion): footwear (crop) | Scales: none

```text
Style: black-and-white manga, crisp ink linework, clean screentone
Scene: bright kitchen table with two wooden chairs and a kettle
Atmosphere: crisp morning sunlight from the left window

Portrait page, 4 panels | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | top tier: two side-by-side panels; bottom tier: two side-by-side panels

Top tier, left panel:
Camera: medium straight-on shot, heads to waist
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes, petite adult build
Clothes: gray cotton sweater
Hands: both hands resting flat on the table
Expression: brows level, eyes steady, lips closed, gaze forward
Pose: seated upright behind the table, shoulders squared

Top tier, right panel:
Camera: medium straight-on shot, heads to waist
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes, petite adult build
Clothes: gray cotton sweater
Hands: both hands gripping the table edge
Expression: brows raised high, eyes wide, mouth open, gaze forward
Pose: seated upright behind the table, torso leaning slightly forward

Bottom tier, left panel:
Camera: low-angle three-quarter medium-wide shot, heads to knees
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes, petite adult build
Clothes: gray cotton sweater, black cargo pants
Hands: right hand pointing at the kettle, left hand on hip
Expression: brows drawn together, eyes narrowed, mouth open, gaze right
Pose: standing beside the chair, torso angled three-quarters right

Bottom tier, right panel:
Camera: high-angle wide establishing shot, full-body
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes, petite adult build
Clothes: gray cotton sweater, black cargo pants, black sneakers
Hands: both arms crossed over her chest
Expression: brows flat, eyes half-lidded, lips pressed tight, gaze down at the kettle
Pose: standing three paces back from the table, weight on left foot
```
"""
        findings, _ = lint.lint_text(doc)
        self.assertEqual(findings, [], f"expected [Repeat justified] to pass clean, got {findings}")

    def test_63_non_visibility_placeholders_are_hard_errors(self):
        cases = [
            "Expression: not visible",
            "Clothes: none visible in crop",
            "Hands: not fully visible",
            "Hands: hidden",
            "Expression: obscured",
            "Expression: brows level [not visible]",
            "Hands: gripping railing [unclear — confirm]",
        ]
        for bad_line in cases:
            doc = f"""
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "beat" -> frozen
Shots: P1 eye-level three-quarter medium shot, head to waist
Omitted (crop/angle/occlusion): lower body | Scales: none

```text
Style: clean manga linework, black ink
Camera: eye-level three-quarter medium shot, head to waist
Scene: narrow wooden hallway with a brass wall lantern
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes
Clothes: mustard-yellow rain jacket
{bad_line}
Pose: standing angled three-quarters right
Atmosphere: warm lantern glow from frame left
```
"""
            findings, _ = lint.lint_text(doc)
            errs = [f for f in findings if f.level == "ERROR" and f.rule == "NO_NON_VISIBILITY_PLACEHOLDER"]
            self.assertTrue(errs, f"expected NO_NON_VISIBILITY_PLACEHOLDER ERROR for {bad_line!r}, got {findings}")

    def test_64_valid_spatial_occlusion_and_collar_state_pass_clean(self):
        doc = """
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "reaching" -> Mara leans forward reaching out of frame
Shots: P1 eye-level three-quarter close-up, head to shoulders
Omitted (crop/angle/occlusion): lower body | Scales: none

```text
Style: clean manga linework, black ink
Camera: eye-level three-quarter close-up, head to shoulders
Scene: narrow wooden hallway with a brass wall lantern
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes
Clothes: bare neck and shoulders, no collar visible
Expression: brows raised, eyes wide, lips parted, gaze right
Pose: torso angled three-quarters right, left arm reaching out of frame
Atmosphere: warm lantern glow from frame left
```
"""
        findings, _ = lint.lint_text(doc)
        self.assertEqual(findings, [], f"valid spatial occlusion should pass clean, got {findings}")

    def test_65_mismatched_layout_panel_count_is_hard_error(self):
        doc = """
Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)
Beats: P1 "a" -> b · P2 "c" -> d
Shots: P1 eye-level three-quarter medium shot · P2 low-angle close-up
Omitted (crop/angle/occlusion): none | Scales: none

```text
Style: clean manga linework, black ink
Scene: quiet wooden hallway
Atmosphere: warm lantern glow

Portrait page, 3 panels | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels

Top tier, full-width panel:
Camera: eye-level three-quarter medium shot, head to waist
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes
Clothes: gray cotton sweater
Pose: standing angled three-quarters right

Bottom tier, full-width panel:
Camera: low-angle close-up, head to shoulders
Character: Mara, adult woman, late 20s, short black hair, sharp gray eyes
Clothes: gray cotton sweater
Pose: facing three-quarters left
```
"""
        findings, _ = lint.lint_text(doc)
        errs = [f for f in findings if f.level == "ERROR" and f.rule == "PANEL_COUNT_MATCH"]
        self.assertTrue(errs, f"expected PANEL_COUNT_MATCH ERROR for layout mismatch, got {findings}")

    def test_66_visual_hedging_warns_and_skips_quoted_dialogue(self):
        hedged = """
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "a" -> b
Shots: P1 eye-level three-quarter medium shot, head to knees
Omitted (crop/angle/occlusion): boots | Scales: none

```text
Style: black-and-white manga, crisp ink linework
Camera: eye-level three-quarter medium shot, head to knees
Scene: dim doorway or window opening onto a bare floor
Character: Ken, adult man, 30s, short dark hair, square jaw
Clothes: dark uniforms or robes, black or dark gray coat
Hands: right hand resting on hip
Expression: brows knit, eyes narrow, lips closed, gaze forward
Dialogue: "Stay or leave right now!" upper oval
Pose: kneeling or leaning forward on the floorboards
Atmosphere: stark overhead fluorescent light
```
"""
        findings, _ = lint.lint_text(hedged)
        self.assertEqual([f for f in findings if f.level == "ERROR"], [])
        warns = [f for f in findings if f.level == "WARNING" and f.rule == "NO_VISUAL_HEDGING"]
        self.assertEqual(len(warns), 4, f"expected 4 visual hedging warnings (skipping Dialogue:), got {warns}")

        clean_dialogue = """
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "a" -> b
Shots: P1 eye-level three-quarter medium shot, head to knees
Omitted (crop/angle/occlusion): boots | Scales: none

```text
Style: black-and-white manga, crisp ink linework
Camera: eye-level three-quarter medium shot, head to knees
Scene: narrow shop entrance with a wooden sign reading "Open or Closed"
Character: Ken, adult man, 30s, short dark hair, square jaw
Clothes: dark navy suit jacket, charcoal trousers
Hands: right hand resting on hip
Expression: brows knit, eyes narrow, mouth open, gaze forward
Dialogue: “Run or hide?” upper oval
Pose: kneeling upright on the floorboards
Atmosphere: stark overhead fluorescent light
```
"""
        findings2, _ = lint.lint_text(clean_dialogue)
        self.assertEqual(findings2, [], f"quoted dialogue/sign and black-and-white should pass clean, got {findings2}")

    def test_67_vague_crowd_count_warns_and_allows_concrete_or_non_people(self):
        vague = """
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "crowd" -> seated crowd
Shots: P1 high-angle wide establishing shot
Omitted (crop/angle/occlusion): none | Scales: none

```text
Style: black-and-white manga, crisp ink linework
Camera: high-angle wide establishing shot
Scene: bare wooden hall with several bystanders watching from the doorway
Character: multiple adult women seated across the floor, varied hair lengths
Clothes: simple light cotton robes
Pose: seated closely on the bare floorboards
Character: many adult men standing along the back wall
Clothes: dark navy suits
Pose: standing upright with hands clasped
Atmosphere: harsh overhead lighting
```
"""
        findings, _ = lint.lint_text(vague)
        self.assertEqual([f for f in findings if f.level == "ERROR"], [])
        warns = [f for f in findings if f.level == "WARNING" and f.rule == "NO_VAGUE_CROWD_COUNT"]
        self.assertEqual(len(warns), 3, f"expected 3 NO_VAGUE_CROWD_COUNT warnings, got {warns}")

        concrete = """
Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)
Beats: P1 "crowd" -> seated crowd
Shots: P1 high-angle wide establishing shot
Omitted (crop/angle/occlusion): none | Scales: none

```text
Style: black-and-white manga, crisp ink linework
Camera: high-angle wide establishing shot
Scene: bare wooden hall with several cardboard boxes stacked beside the wall
Character: ~10–12 seated adult women across the floor, varied hair lengths
Clothes: simple light cotton robes
Pose: seated closely facing multiple directions on the floorboards
Character: 2 adult men standing along the back wall
Clothes: dark navy suits
Pose: standing upright with hands clasped
Atmosphere: harsh overhead lighting
```
"""
        findings2, _ = lint.lint_text(concrete)
        self.assertEqual(findings2, [], f"concrete counts and non-people phrases should pass clean, got {findings2}")


# --- v2.4.0: Consolidated Doc & Architecture Tests ---
class V240DocTests(unittest.TestCase):
    def read(self, rel):
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            return fh.read()

    def test_68_version_markers_and_branch_urls(self):
        skill = self.read("SKILL.md")
        inv = self.read("modules/visual-inventory.md")
        manga = self.read("modes/manga-comic.md")
        self.assertIn("Runtime Kernel (v2.4.7)", skill)
        self.assertIn("**Framework Version:** v2.4.7", skill)
        self.assertIn("**Framework Version:** v2.4.7", inv)
        self.assertIn("main/modes/manga-comic.md", skill)
        self.assertIn("main/modes/single-image.md", skill)
        self.assertIn("main/modules/visual-inventory.md", skill)
        self.assertIn("main/examples/EXAMPLE-action-diagonal-page.md", manga)
        self.assertNotIn("v2.3.4-inspection-gate", skill + manga + inv)
        self.assertNotIn("modest bust", skill.lower())

    def test_69_contradictions_resolved_and_kernel_trimmed(self):
        skill = self.read("SKILL.md")
        manga = self.read("modes/manga-comic.md")
        single = self.read("modes/single-image.md")
        self.assertLessEqual(len(skill.splitlines()), 145, "SKILL.md should stay trimmed near ~120-140 lines")
        # Stop-and-Ask vs Step 0 OC fallback
        self.assertIn("Step 0's fallback wins", skill)
        # Scene override placement unified (Camera -> Scene override -> character blocks)
        self.assertIn("`Camera:` → panel-local `Scene:` override", skill)
        self.assertIn("`Camera:` → optional panel-local `Scene:` override", manga)
        # Lead-up reference is suggested, never auto-generated
        self.assertIn("**suggest** the user render a clean lead-up frame", skill)
        self.assertNotIn("generate the lead-up frame first", single)
        # Surgical image-edit exemption keeps Step 0 cast and 18+ age locks
        self.assertIn("exempt from full 10-rule grammar regeneration", skill)
        self.assertIn("Keep Step 0 cast and 18+ age locks intact on edits.", skill)
        # Power = moderate low angle
        self.assertIn("Power / threat / entrance | Moderate low angle", skill)
        self.assertIn("Power / threat / scale:** moderate low angle", manga)

    def test_70_rc4_fixes_and_workflows_present(self):
        skill = self.read("SKILL.md")
        manga = self.read("modes/manga-comic.md")
        inv = self.read("modules/visual-inventory.md")
        # Concrete counts, no A-or-B hedging, spread ratio, non-visibility ban
        self.assertIn("Concrete Counts", skill)
        self.assertIn('no `"A or B"` visual hedging', skill)
        self.assertIn("3:2 (Photo Print)", skill)
        self.assertIn("3:2 (Photo Print)", inv)
        self.assertIn("lower-body garments/props and every visible face", inv)
        # Use Case 3 (Major Beats) & Use Case 4 (Surgical Fixes)
        self.assertIn("Beat budget:", manga)
        self.assertIn("Continuity across time skips & outfit changes:", manga)
        self.assertIn("Inspect the bad render first:", skill)
        self.assertIn("Edit the attached image.", skill)
        # Inspection gate & rc4 rules stay in visual-inventory.md, out of kernel
        self.assertIn("Hard Inspection Gate", inv)
        self.assertIn("100 px numbered coordinate grid", inv)
        self.assertIn("2× Lanczos upscale", inv)
        self.assertIn("gamma ≈ 1.8", inv)
        self.assertIn("Panel count & layout:", inv)
        for needle in ("Grid Pass", "coordinate grid", "Lanczos", "gamma", "read_file"):
            self.assertNotIn(needle, skill, needle)


# --- v2.4.1: Step 0 name+age lookup, explicit adult age anchors, under-18 hard error, animal exemption ---
class V241AgeAnchorLintTests(unittest.TestCase):
    H = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
         "Beats: P1 \"a\" -> a\nShots: P1 eye-level three-quarter medium shot\n"
         "Omitted (crop/angle/occlusion): none | Scales: none")

    def findings_for(self, *char_lines):
        fence = ("Style: clean manga linework\nCamera: eye-level three-quarter medium shot\nScene: quiet kitchen\n"
                 + "\n".join(char_lines) + "\nPose: standing beside the counter, shoulders level\n")
        findings, nf = lint.lint_text(doc(self.H, fence))
        self.assertEqual(nf, 1)
        return findings

    def rules(self, findings, level=None):
        return [f.rule for f in findings if level is None or f.level == level]

    def test_71_under_18_numeric_ages_are_hard_errors(self):
        for bad in ("Character: Rina, 17-year-old woman, short black hair",
                    "Character: Ken, 16 yo man, short dark hair",
                    "Character: Ken, man, age 15, short dark hair",
                    "Character: Rina, woman, aged 12, black hair",
                    "Character: Rina, 17 year old woman, black hair"):
            f = self.findings_for(bad)
            self.assertIn("CHARACTER_UNDERAGE_AGE", self.rules(f, "ERROR"), bad + " " + str(f))

    def test_72_18_year_old_and_older_pass(self):
        for good in ("Character: Rina, 18-year-old woman, short black hair",
                     "Character: Rina, 25-year-old woman, short black hair",
                     "Character: Ken, 30-year-old man, short dark hair",
                     "Character: Ken, man in his 30s, short dark hair",
                     "Character: Rina, early-20s woman, short black hair",
                     "Character: Rina, woman in her mid-20s, short black hair",
                     "Character: Rina, woman in her late 20s, short black hair",
                     "Character: Rina, 18+ woman, short black hair",
                     "Character: Mara, adult woman, late 20s, short black hair"):
            f = self.findings_for(good)
            self.assertEqual(f, [], good + " " + str(f))

    def test_73_underage_error_fails_cli_exit_code(self):
        fence = ("Style: clean manga linework\nCamera: eye-level three-quarter medium shot\nScene: quiet kitchen\n"
                 "Character: Rina, 17-year-old woman, short black hair\nPose: standing beside the counter\n")
        code, out = run(doc(self.H, fence))
        self.assertEqual(code, 1, out)
        self.assertIn("[CHARACTER_UNDERAGE_AGE]", out)

    def test_74_young_or_mature_alone_is_not_an_adult_cue(self):
        for bad in ("Character: Ren, young woman, short auburn hair, amber eyes",
                    "Character: Ren, young man, short auburn hair",
                    "Character: Ren, mature woman, short auburn hair"):
            f = self.findings_for(bad)
            self.assertIn("CHARACTER_GENDER_CUE", self.rules(f, "WARNING"), bad + " " + str(f))
            self.assertEqual(self.rules(f, "ERROR"), [], bad)

    def test_75_bare_adult_without_age_warns(self):
        for bare in ("Character: Rina, adult woman, short black hair, gray eyes",
                     "Character: Ken, adult man, shaved head, short dark beard"):
            f = self.findings_for(bare)
            self.assertIn("CHARACTER_BARE_ADULT_NO_AGE", self.rules(f, "WARNING"), bare + " " + str(f))
            self.assertEqual(self.rules(f, "ERROR"), [], bare)
        # bare adult plus an adult bracket, or an age next to the name, is fine
        for ok in ("Character: Rina, adult woman, late 20s, short black hair",
                   "Character: Rina, 25-year-old woman, petite adult build",
                   "Character: Rina, woman in her mid-20s, petite adult build"):
            self.assertEqual(self.findings_for(ok), [], ok)

    def test_76_ordinary_animals_skip_gender_cue(self):
        for animal in ("Character: Momo, orange tabby cat, green eyes, white paws",
                       "Character: Kuro, black dog with a red collar",
                       "Character: grey wolf, yellow eyes",
                       "Character: brown owl perched on a branch"):
            f = self.findings_for(animal)
            self.assertEqual(f, [], animal + " " + str(f))

    def test_77_humanoid_animal_combos_are_still_checked(self):
        for humanoid in ("Character: Momo, cat girl, orange hair, cat ears",
                         "Character: Momo, cat-girl, orange hair",
                         "Character: Momo, catgirl, orange hair",
                         "Character: Kira, fox woman, long red hair",
                         "Character: Garm, wolf man, gray hair"):
            f = self.findings_for(humanoid)
            self.assertIn("CHARACTER_GENDER_CUE", self.rules(f, "WARNING"), humanoid + " " + str(f))
        # humanoid with a proper 18+ anchor is clean
        self.assertEqual(self.findings_for("Character: Momo, 22-year-old cat girl, orange hair, cat ears"), [])

    def test_78_animal_with_underage_human_age_still_errors(self):
        f = self.findings_for("Character: Momo, cat girl, 15-year-old, orange hair")
        self.assertIn("CHARACTER_UNDERAGE_AGE", self.rules(f, "ERROR"), str(f))


class V241DocTests(unittest.TestCase):
    def read(self, rel):
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            return fh.read()

    def test_79_step0_name_age_lookup_and_age_anchor(self):
        skill = self.read("SKILL.md")
        self.assertIn("canon name, canon age, and timeline/version", skill)
        self.assertIn("25-year-old woman", skill)
        self.assertIn("woman in her mid-20s", skill)
        self.assertIn("aged-up 18+ adult version", skill)
        self.assertIn("## Step 0 — Canon Cast & Proportion Locks", skill)
        self.assertNotIn("depicting any minor", skill)
        self.assertLessEqual(len(skill.splitlines()), 126, "SKILL.md should stay lean around 120-126 lines")
        for rel in ("examples/EXAMPLE-page-01-spec-and-prompt.md", "examples/EXAMPLE-action-diagonal-page.md",
                    "modes/single-image.md"):
            text = self.read(rel)
            self.assertNotIn("adult woman,", text, rel)
            self.assertNotIn("adult man,", text, rel)
        self.assertNotIn("v2.4.0-consolidation", skill)

    def test_80_internal_urls_point_to_main(self):
        for rel in ("SKILL.md", "README.md", "modes/manga-comic.md"):
            for line in self.read(rel).splitlines():
                if "raw.githubusercontent.com/sdepo/grok-prompt-helper/" in line:
                    self.assertIn("grok-prompt-helper/main/", line, rel + ": " + line)


# --- v2.4.3: metadata outside the fence, Character metric math, anti-compression batch gate docs ---
class V242LintTests(unittest.TestCase):
    H = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
         "Beats: P1 \"a\" -> a\nShots: P1 eye-level three-quarter medium shot\n"
         "Omitted (crop/angle/occlusion): none | Scales: none")
    BODY = ("Style: clean manga linework\nCamera: eye-level three-quarter medium shot\nScene: quiet kitchen\n"
            "Character: Rina, 25-year-old woman, short black hair, gray eyes, petite adult build\n"
            "Clothes: white cotton blouse, navy skirt\n"
            "Pose: standing beside the counter, shoulders level\n")

    def lint(self, text):
        findings, nf = lint.lint_text(text)
        return findings

    def test_81_control_passes_clean(self):
        self.assertEqual(self.lint(doc(self.H, self.BODY)), [])

    def test_82_intent_inside_fence_is_error(self):
        f = self.lint(doc(self.H, "Intent: focal point = Rina | mood = calm\n" + self.BODY))
        self.assertIn("METADATA_INSIDE_FENCE", [x.rule for x in f if x.level == "ERROR"])
        code, out = run(doc(self.H, "Intent: focal point = Rina | mood = calm\n" + self.BODY))
        self.assertEqual(code, 1, out)

    def test_83_aspect_ratio_inside_fence_is_error(self):
        f = self.lint(doc(self.H, self.BODY + "Aspect ratio: 2:3 portrait\n"))
        self.assertIn("METADATA_INSIDE_FENCE", [x.rule for x in f if x.level == "ERROR"])
        f2 = self.lint(doc(self.H, self.BODY.replace("Scene: quiet kitchen", "Aspect Ratio: 16:9 landscape\nScene: quiet kitchen")))
        self.assertIn("METADATA_INSIDE_FENCE", [x.rule for x in f2 if x.level == "ERROR"])

    def test_84_intent_and_aspect_outside_fence_pass(self):
        outside = F + "text\nIntent: focal point = Rina | mood = calm\nAspect ratio: 2:3 portrait\n" + F + "\n\n"
        text = "# fixture\n\n" + outside + self.H + "\n\n" + F + "text\n" + self.BODY + F + "\n"
        self.assertEqual(self.lint(text), [])
        code, out = run_file(os.path.join(ROOT, "modes", "single-image.md"))
        self.assertEqual(code, 0, out)
        self.assertIn("0 warning(s)", out)

    def test_85_character_metric_math_warns(self):
        for meas in ("168 cm", "168cm", "55 kg", "55kg"):
            body = self.BODY.replace("petite adult build", "petite adult build, " + meas)
            f = self.lint(doc(self.H, body))
            warns = [x for x in f if x.rule == "CHARACTER_METRIC_MATH"]
            self.assertEqual(len(warns), 1, f"{meas}: {[(x.rule, x.msg) for x in f]}")
            self.assertEqual(warns[0].level, "WARNING")
            self.assertFalse([x for x in f if x.level == "ERROR"], meas)

    def test_86_metric_math_outside_character_not_flagged(self):
        body = self.BODY.replace("Scene: quiet kitchen", "Scene: quiet kitchen, a 30 cm wooden cutting board on the counter")
        self.assertEqual([x for x in self.lint(doc(self.H, body)) if x.rule == "CHARACTER_METRIC_MATH"], [])
        body2 = self.BODY.replace("petite adult build", "petite adult build with a 5cm-wide ribbon")
        # "5cm-wide" is still a cm measurement in Character:
        self.assertEqual(len([x for x in self.lint(doc(self.H, body2)) if x.rule == "CHARACTER_METRIC_MATH"]), 1)


class V242DocTests(unittest.TestCase):
    def read(self, rel):
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            return fh.read()

    def test_87_batch_gate_routing_and_reanchor(self):
        skill = self.read("SKILL.md")
        self.assertIn("## Batch Delivery & Output Gate", skill)
        self.assertIn("**>2 standalone prompts** or **>1 full manga page**", skill)
        self.assertIn("Delivered: 1–2 of N | Next: ...", skill)
        self.assertIn("**1-prompt** request goes straight to that 1 full-spec prompt", skill)
        self.assertIn("Turn 1 and every revision turn", skill)
        self.assertIn("fetch matching modules alongside the mode file on Turn 1", skill)
        self.assertIn("lifted/bunched/displaced clothing, underwear/swimwear, skin marks, blush/tears", skill)
        self.assertIn("failure-triggered", skill)
        self.assertIn("preserve established character locks, accepted corrections, reference roles, and completed batches", skill)
        self.assertIn("main/tools/lint_fence.py", skill)
        self.assertIn("no cm/kg/cup math", skill)
        self.assertIn("causal/prior-event phrasing", skill)
        self.assertIn("hanging from the shoulder", skill)
        self.assertLess(skill.index("## Batch Delivery & Output Gate"), skill.index("## Mandatory Pre-Fence Evidence Header"))
        self.assertLessEqual(len(skill.splitlines()), 126)

    def test_88_single_image_outside_fence_layout_and_manga_batch_note(self):
        single = self.read("modes/single-image.md")
        self.assertGreaterEqual(single.count("OUTSIDE THE COPY-PASTE FENCE"), 3)
        self.assertIn("Never put \x60Intent:\x60 or \x60Aspect ratio:\x60 inside the prompt fence", single)
        self.assertIn("full 3-part layout", single)
        manga = self.read("modes/manga-comic.md")
        self.assertIn("Batch Delivery & Output Gate", manga)
        self.assertIn("1 full manga page per turn", manga)
        self.assertIn("v2.4.5", self.read("README.md"))
        self.assertNotIn("v2.4.1", self.read("README.md"))



# --- v2.4.3: single-line compression, bare none placeholders, Mode M cap & real re-fetch docs ---
AB_DIR = os.path.join(os.path.dirname(ROOT), "ab-test")


class V243LintTests(unittest.TestCase):
    H = ("Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)\n"
         "Beats: P1 \"a\" -> a · P2 \"b\" -> b\nShots: P1 eye-level wide shot · P2 eye-level close-up\n"
         "Omitted (crop/angle/occlusion): none | Scales: none")
    HEAD = ("Style: clean manga linework\n\nScene: quiet station waiting room\n\n"
            "Atmosphere: dim lamp light\n\n"
            "Portrait page, 2 panels | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels\n\n")
    P1 = ("Top tier, wide panel:\nCamera: eye-level wide shot\n"
          "Character: Rina, 25-year-old woman, short black hair, gray eyes, petite adult build\n"
          "Clothes: white cotton blouse, navy skirt\n"
          "Hands: both hands resting on her knees\n"
          "Expression: brows level, eyes calm, mouth closed, gaze toward the door\n"
          "Pose: seated on the bench, shoulders level\n")
    P2 = ("Bottom tier, full-width close panel:\nCamera: eye-level close-up\n"
          "Scene: wooden bench with a folded navy coat on the seat\n"
          "Atmosphere: warm lamp glow\n")

    def page(self, p1=None, p2=None):
        return doc(self.H, self.HEAD + (self.P1 if p1 is None else p1) + "\n" + (self.P2 if p2 is None else p2))

    def rules(self, text, level="ERROR"):
        findings, _ = lint.lint_text(text)
        return [x.rule for x in findings if x.level == level]

    def test_89_control_page_passes_clean(self):
        self.assertEqual(lint.lint_text(self.page())[0], [])

    def test_90_single_line_compressed_panel_is_error(self):
        collapsed = ("Top tier, wide panel: Camera: eye-level wide shot Character: Rina, 25-year-old woman, short black hair, gray eyes, petite adult build "
                     "Clothes: white cotton blouse, navy skirt Hands: both hands resting on her knees "
                     "Expression: brows level, eyes calm, mouth closed, gaze toward the door Pose: seated on the bench, shoulders level\n")
        text = self.page(p1=collapsed)
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", self.rules(text))
        code, out = run(text)
        self.assertEqual(code, 1, out)
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", out)
        # two labels on one line is already a collapse
        two = self.P1.replace("Camera: eye-level wide shot\n", "Camera: eye-level wide shot ")
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", self.rules(self.page(p1=two)))

    def test_91_colons_and_quoted_text_no_false_positive(self):
        p1 = self.P1.replace("Expression: brows level, eyes calm, mouth closed, gaze toward the door\n",
                             "Expression: brows level, eyes calm, mouth closed, gaze toward the door\n"
                             "Dialogue: \"Time: 03:00. Camera: ready, Pose: still.\" — bubble above Rina\n")
        p2 = self.P2.replace("Scene: wooden bench with a folded navy coat on the seat",
                             "Scene: wooden bench, note: wet floor, sign: Platform 2, clock showing 03:00")
        text = self.page(p1=p1, p2=p2)
        self.assertNotIn("SINGLE_LINE_COMPRESSED_FENCE", self.rules(text))
        # a tier cue followed by ONE label on the same line is not 2+ labels
        one = self.P1.replace("Top tier, wide panel:\nCamera:", "Top tier, wide panel: Camera:")
        self.assertNotIn("SINGLE_LINE_COMPRESSED_FENCE", self.rules(self.page(p1=one)))
        # labels inside curly quotes are ignored too
        curly = self.P1.replace("Pose: seated on the bench, shoulders level",
                                "Pose: seated on the bench, shoulders level, holding a card reading \u201cHands: up. Expression: calm\u201d")
        self.assertNotIn("SINGLE_LINE_COMPRESSED_FENCE", self.rules(self.page(p1=curly)))

    def test_92_bare_none_on_character_fields_is_error(self):
        for field in ("Character", "Clothes", "Hands", "Expression", "Pose"):
            for val in ("none", "None", "none.", "n/a", "N/A"):
                p2 = self.P2 + f"{field}: {val}\n"
                errs = [x for x in lint.lint_text(self.page(p2=p2))[0]
                        if x.level == "ERROR" and x.rule == "NO_NON_VISIBILITY_PLACEHOLDER"]
                self.assertTrue(errs, f"{field}: {val}")
        code, out = run(self.page(p2=self.P2 + "Character: none\n"))
        self.assertEqual(code, 1, out)

    def test_93_none_in_prose_no_false_positive(self):
        repl = {
            "Clothes:": ("Clothes: white cotton blouse, navy skirt", "Clothes: white blouse, none of the buttons fastened"),
            "Hands:": ("Hands: both hands resting on her knees", "Hands: empty hands, fingers relaxed"),
            "Pose:": ("Pose: seated on the bench, shoulders level", "Pose: seated, none of her weight on the left leg"),
            "Expression:": ("Expression: brows level, eyes calm, mouth closed, gaze toward the door",
                            "Expression: brows level, eyes calm, mouth closed, gaze on none of the passengers in particular"),
        }
        for field, (a, b) in repl.items():
            p1 = self.P1.replace(a, b)
            self.assertNotEqual(p1, self.P1)
            errs = [r for r in self.rules(self.page(p1=p1)) if r == "NO_NON_VISIBILITY_PLACEHOLDER"]
            self.assertEqual(errs, [], b)
        # object-only panel with no character fields passes clean
        self.assertEqual(lint.lint_text(self.page())[0], [])

    def test_94_collapsed_line_bare_none_segments_flagged(self):
        p2 = ("Bottom tier, full-width close panel: Camera: low wide shot Scene: wet floor "
              "Character: none Hands: none Expression: none Pose: none\n")
        findings, _ = lint.lint_text(self.page(p2=p2))
        rules = [x.rule for x in findings if x.level == "ERROR"]
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", rules)
        n = len([x for x in findings if x.rule == "NO_NON_VISIBILITY_PLACEHOLDER" and x.level == "ERROR"])
        self.assertEqual(n, 4, [(x.rule, x.msg) for x in findings])

    def test_95_live_regression_files(self):
        p2 = os.path.join(AB_DIR, "v242-pass2-manga-continuation.md")
        six = os.path.join(AB_DIR, "v242-test-6panel-manga.md")
        if not (os.path.exists(p2) and os.path.exists(six)):
            self.skipTest("live regression captures not present beside the repo")
        with open(p2, encoding="utf-8") as fh:
            f2, n2 = lint.lint_text(fh.read())
        self.assertEqual(n2, 3)
        self.assertEqual(len([x for x in f2 if x.rule == "SINGLE_LINE_COMPRESSED_FENCE"]), 3)
        with open(six, encoding="utf-8") as fh:
            f6, _ = lint.lint_text(fh.read())
        msgs = [x.msg for x in f6 if x.rule == "NO_NON_VISIBILITY_PLACEHOLDER"]
        for want in ("'Character:' ('none')", "'Hands:' ('none')", "'Expression:' ('none')", "'Pose:' ('none')"):
            self.assertTrue(any(want in m for m in msgs), want)


class V243DocTests(unittest.TestCase):
    def read(self, rel):
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            return fh.read()

    def test_96_docs_v243(self):
        B = chr(96)
        skill = self.read("SKILL.md")
        manga = self.read("modes/manga-comic.md")
        self.assertIn("Runtime Kernel (v2.4.7)", skill)
        self.assertLessEqual(len(skill.splitlines()), 125)
        self.assertIn("never print " + B + "Loaded:" + B + " unless you issued one; if a fetch fails, report that instead", skill)
        self.assertIn("mid-chat mode switch (M \u2194 S)", skill)
        self.assertIn("starts on its own new line\u2014never collapse fields onto one line", skill)
        self.assertIn("names every on-body garment, base layer, or exposed bare region visible inside the crop", skill)
        self.assertIn("only on panels where that surface is actually unoccupied", skill)
        self.assertNotIn("above the fences", manga)
        self.assertNotIn("below the fences", manga)
        self.assertNotIn("assemble fences", manga)
        self.assertIn("assemble only the current turn's single page fence", manga)
        self.assertIn("**Never deliver more than 1 full manga page per turn**, even if the user asks for all pages at once", manga)
        self.assertIn("Visibility-driven fields:", manga)
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", self.read("tools/lint_fence.py"))


# --- v2.4.4: Camera Sightline & Facing Contract advisory warnings ---
class V244SightlineTests(unittest.TestCase):
    H1 = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
          "Beats: P1 \"a\" -> a\nShots: P1 rear\n"
          "Omitted (crop/angle/occlusion): none | Scales: none")
    H2 = ("Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)\n"
          "Beats: P1 \"a\" -> a · P2 \"b\" -> b\nShots: P1 front · P2 rear\n"
          "Omitted (crop/angle/occlusion): none | Scales: none")

    def rules(self, text):
        findings, _ = lint.lint_text(text)
        return [f.rule for f in findings]

    def single(self, body):
        return doc(self.H1, body)

    # (a)
    def test_97a_rear_side_frontal_face_no_head_turn_warns(self):
        body = ("Style: clean anime linework\n"
                "Camera: slightly low three-quarter rear-side shot, 35mm, framed from head to mid-thigh\n"
                "Scene: quiet kitchen, cleared table\n"
                "Character: Yor, 27-year-old woman, long straight black hair, red eyes, tall slender adult build\n"
                "Clothes: red long-sleeve sweater, black pencil skirt bunched at the waist\n"
                "Expression: eyes wide, brows raised, lips parted, gaze downward\n"
                "Pose: bent forward at the waist over the table, back and hips angled toward the camera in the foreground, legs straight\n")
        self.assertIn("CAMERA_SIGHTLINE_MISMATCH", self.rules(self.single(body)))

    # (b)
    def test_97b_rear_side_with_head_turn_and_singular_eye_clean(self):
        body = ("Style: clean anime linework\n"
                "Camera: slightly low three-quarter rear-side shot, 35mm, framed from head to mid-thigh\n"
                "Scene: quiet kitchen, cleared table\n"
                "Character: Yor, 27-year-old woman, long straight black hair, visible red eye in side profile, tall slender adult build\n"
                "Clothes: red long-sleeve sweater, black pencil skirt bunched at the waist\n"
                "Expression: visible eye wide, brow raised, lips parted, gaze downward\n"
                "Pose: bent forward at the waist over the table, back and hips angled toward the camera in the foreground, "
                "head turned over her near shoulder in side profile, legs straight\n")
        rules = self.rules(self.single(body))
        self.assertNotIn("CAMERA_SIGHTLINE_MISMATCH", rules)
        self.assertNotIn("NON_FRONTAL_MISSING_FACING_ANCHOR", rules)

    # (c)
    def test_97c_non_frontal_pose_without_facing_anchor_warns(self):
        body = ("Style: clean anime linework\n"
                "Camera: eye-level rear view from behind, 50mm, framed from head to knees\n"
                "Scene: quiet kitchen, cleared table\n"
                "Character: Yor, 27-year-old woman, long straight black hair, tall slender adult build\n"
                "Clothes: red long-sleeve sweater, black pencil skirt\n"
                "Pose: bent forward at the waist over the table, legs straight, hips raised\n")
        self.assertIn("NON_FRONTAL_MISSING_FACING_ANCHOR", self.rules(self.single(body)))

    # (d)
    def test_97d_non_frontal_pose_with_facing_anchor_clean(self):
        body = ("Style: clean anime linework\n"
                "Camera: eye-level rear view from behind, 50mm, framed from head to knees\n"
                "Scene: quiet kitchen, cleared table\n"
                "Character: Yor, 27-year-old woman, long straight black hair, tall slender adult build\n"
                "Clothes: red long-sleeve sweater, black pencil skirt\n"
                "Pose: back and hips angled toward the camera in the foreground, torso bent away over the table, legs straight\n")
        self.assertNotIn("NON_FRONTAL_MISSING_FACING_ANCHOR", self.rules(self.single(body)))

    def _page(self, p1_char, p2_cam, p2_char, p2_pose):
        return ("Style: clean anime linework\nScene: quiet kitchen, cleared table\n\n"
                "Top tier, wide panel:\n"
                "Camera: eye-level three-quarter medium shot, 35mm, framed from head to knees\n"
                "Character: " + p1_char + "\n"
                "Clothes: red long-sleeve sweater, black pencil skirt\n"
                "Pose: standing beside the table facing the camera, shoulders level\n\n"
                "Bottom tier, wide panel:\n"
                "Camera: " + p2_cam + "\n"
                "Character: " + p2_char + "\n"
                "Clothes: red long-sleeve sweater, black pencil skirt\n"
                "Pose: " + p2_pose + "\n")

    FULL = "Yor, 27-year-old woman, long straight black hair, red eyes, tall slender adult build"
    NOEYES = "Yor, 27-year-old woman, long straight black hair, tall slender adult build"
    REAR = "eye-level rear view from behind, 50mm, framed from head to knees"
    REARPOSE = "back and hips angled toward the camera in the foreground, torso facing away toward the counter"

    # (e)
    def test_97e_rear_panel_omitting_eye_color_is_not_drift(self):
        fence = self._page(self.FULL, self.REAR, self.NOEYES, self.REARPOSE)
        self.assertNotIn("CHARACTER_DRIFT_MUTATION", self.rules(doc(self.H2, fence)))

    def test_97e2_front_panel_omitting_eye_color_still_drifts(self):
        fence = self._page(self.FULL, "eye-level front medium shot, 50mm, framed from head to knees", self.NOEYES,
                           "standing beside the table facing the camera, shoulders level")
        self.assertIn("CHARACTER_DRIFT_MUTATION", self.rules(doc(self.H2, fence)))

    def test_97e3_rear_panel_changing_hair_still_drifts(self):
        fence = self._page(self.FULL, self.REAR, "Yor, 27-year-old woman, short brown hair, tall slender adult build", self.REARPOSE)
        self.assertIn("CHARACTER_DRIFT_MUTATION", self.rules(doc(self.H2, fence)))

    def test_97e4_rear_first_then_front_with_eyes_is_not_drift(self):
        fence = ("Style: clean anime linework\nScene: quiet kitchen, cleared table\n\n"
                 "Top tier, wide panel:\n"
                 "Camera: " + self.REAR + "\n"
                 "Character: " + self.NOEYES + "\n"
                 "Clothes: red long-sleeve sweater, black pencil skirt\n"
                 "Pose: " + self.REARPOSE + "\n\n"
                 "Bottom tier, wide panel:\n"
                 "Camera: eye-level three-quarter medium shot, 35mm, framed from head to knees\n"
                 "Character: " + self.FULL + "\n"
                 "Clothes: red long-sleeve sweater, black pencil skirt\n"
                 "Pose: standing beside the table facing the camera, shoulders level\n")
        self.assertNotIn("CHARACTER_DRIFT_MUTATION", self.rules(doc(self.H2, fence)))

    # (f) the real orientation failure, split to one field per line, plus its original single-line form
    RECENT = [
        "Style: modern Spy x Family anime style, clean expressive linework, soft shading, series-accurate character design",
        "Camera: slightly low three-quarter rear-side shot, 35mm, framed from head to mid-thigh",
        "Scene: Forger family kitchen, table cleared of dishes, single glass of water near the edge",
        "Character: Yor Forger, 27-year-old woman, long straight black hair falling forward over one shoulder, red eyes, tall slender build",
        "Clothes: red long-sleeve sweater, black pencil skirt bunched around the waist",
        "Hands: both palms flat on the table surface, fingers spread",
        "Expression: eyes wide, brows raised, lips parted, clear red blush across cheeks and neck, gaze downward",
        "Pose: bent forward at the waist over the table, legs straight, hips raised, weight on the balls of the feet",
        "Character: Loid Forger, 30-year-old man, blond hair, glasses",
        "Clothes: white dress shirt with sleeves rolled to the elbows, dark trousers",
        "Hands: right hand holding a wooden ruler raised, left hand resting on the lower back",
        "Expression: eyes steady, brows level, mouth closed, gaze on the raised ruler",
        "Pose: standing three-quarters beside the table",
        "Atmosphere: quiet domestic evening, soft overhead lighting",
    ]

    def test_97f_recent_orientation_failure_multiline_caught(self):
        rules = self.rules(self.single("\n".join(self.RECENT) + "\n"))
        self.assertIn("CAMERA_SIGHTLINE_MISMATCH", rules)
        self.assertIn("NON_FRONTAL_MISSING_FACING_ANCHOR", rules)

    def test_97f2_recent_orientation_failure_single_line_caught(self):
        rules = self.rules(self.single(" ".join(self.RECENT) + "\n"))
        self.assertIn("SINGLE_LINE_COMPRESSED_FENCE", rules)
        self.assertIn("CAMERA_SIGHTLINE_MISMATCH", rules)
        self.assertIn("NON_FRONTAL_MISSING_FACING_ANCHOR", rules)

    def test_97g_over_the_shoulder_far_character_face_not_mismatch(self):
        body = ("Style: clean anime linework\n"
                "Camera: eye-level over-the-shoulder medium shot from behind Ren, 50mm, framed from heads to waists\n"
                "Scene: rainy rooftop\n"
                "Character: Voss, 38-year-old man, buzz-cut black hair, heavy muscular adult build\n"
                "Expression: brows raised, eyes wide, mouth open shouting, gaze toward Ren in the foreground\n"
                "Pose: standing center frame facing the camera, shoulders hunched\n")
        self.assertNotIn("CAMERA_SIGHTLINE_MISMATCH", self.rules(self.single(body)))

    def test_97h_docs_v244(self):
        with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as fh:
            skill = fh.read()
        self.assertIn("Runtime Kernel (v2.4.7)", skill)
        self.assertIn("Camera Sightline & Facing Contract", skill)
        self.assertIn("angle-visible verbatim phrases", skill)
        self.assertLessEqual(len(skill.splitlines()), 126)


# --- v2.4.5: NEGATIVE_FACING_CUE advisory warning ---
class V245NegativeFacingTests(unittest.TestCase):
    H1 = V244SightlineTests.H1

    def rules(self, text):
        findings, _ = lint.lint_text(text)
        return [f.rule for f in findings]

    def body(self, pose):
        return ("Style: clean anime linework\n"
                "Camera: slightly low three-quarter rear-side shot, 35mm, framed from head to mid-thigh\n"
                "Scene: quiet kitchen, cleared table\n"
                "Character: Hana, 25-year-old woman, shoulder-length brown hair, tall slender adult build\n"
                "Clothes: white blouse, gray pleated skirt\n"
                "Pose: " + pose + "\n")

    def single(self, b):
        return doc(self.H1, b)

    # (a)
    def test_98a_without_facing_lens_warns(self):
        b = self.body("bent forward at the waist over the table on frame-left, back and hips angled toward the camera in the foreground, head turned over her near shoulder in side profile without facing the lens")
        self.assertIn("NEGATIVE_FACING_CUE", self.rules(self.single(b)))

    # (b)
    def test_98b_not_facing_camera_warns(self):
        b = self.body("standing at frame-right, torso angled toward the camera, head in left-facing side profile not facing the camera")
        self.assertIn("NEGATIVE_FACING_CUE", self.rules(self.single(b)))

    def test_98b2_never_and_avoid_facing_warn(self):
        for phrase in ("never facing the viewer", "avoid facing the camera", "Without Facing the lens"):
            b = self.body("standing at frame-right, torso angled toward the camera, head in left-facing side profile " + phrase)
            self.assertIn("NEGATIVE_FACING_CUE", self.rules(self.single(b)), phrase)

    # (c)
    def test_98c_positive_facing_clean(self):
        b = self.body("bent forward at the waist over the table on frame-left, hips on frame-right angled toward the camera in the foreground, head aligned naturally with spine in left-facing side profile")
        self.assertNotIn("NEGATIVE_FACING_CUE", self.rules(self.single(b)))

    def test_98d_negative_facing_outside_pose_ignored(self):
        b = self.body("standing at frame-right, torso angled toward the camera, head in left-facing side profile").replace(
            "Scene: quiet kitchen, cleared table", "Scene: quiet kitchen, cleared table, a chair turned not facing the window")
        self.assertNotIn("NEGATIVE_FACING_CUE", self.rules(self.single(b)))

    def test_98e_docs_v245(self):
        with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as fh:
            skill = fh.read()
        self.assertIn("Runtime Kernel (v2.4.7)", skill)
        self.assertIn("Target-Region Angle Alignment", skill)
        self.assertIn("Screen-Space Anchoring & Positive Facing Cues", skill)
        self.assertLessEqual(len(skill.splitlines()), 124)


# --- v2.4.6: Step 0 trim to Canon Cast & Proportion Locks ---
class V246Step0TrimTests(unittest.TestCase):
    def read(self, rel):
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            return fh.read()

    def test_99a_step0_renamed_and_aged_up_default(self):
        skill = self.read("SKILL.md")
        self.assertIn("Runtime Kernel (v2.4.7)", skill)
        self.assertIn("## Step 0 — Canon Cast & Proportion Locks", skill)
        self.assertNotIn("Safety Gate", skill)
        self.assertIn("canon name, canon age, and timeline/version", skill)
        self.assertIn("Default ambiguous or younger canon characters to a clearly aged-up 18+ adult version with mature adult facial structure and proportions.", skill)
        self.assertIn("Petite adult women get clearly mature adult cues", skill)
        self.assertIn("6. **Text-story scene & prop specificity (silent):**", skill)
        self.assertIn("Keep Step 0 cast and 18+ age locks intact on edits.", skill)
        self.assertLessEqual(len(skill.splitlines()), 120)

    def test_99b_dropped_moderation_strings_absent(self):
        dropped = ("safety gate", "hard stop (always", "depicting any minor", "filter refusal",
                   "never reword to bypass", "real-person", "real people", "adult/safety gate", "step 0 gate")
        for rel in ("SKILL.md", "README.md", "modes/single-image.md", "modes/manga-comic.md",
                    "modules/visual-inventory.md", "project/panel-specs/TEMPLATE-page-01.md"):
            low = self.read(rel).lower()
            for needle in dropped:
                self.assertNotIn(needle, low, rel + ": " + needle)

    def test_99c_mode_module_template_wording(self):
        single = self.read("modes/single-image.md")
        self.assertIn("Step 0 locks (incl. references)", single)
        self.assertIn("7. **Cast locks:** apply core Step 0 canon and 18+ age locks to every person in reference images.", single)
        self.assertIn("Step 0 locks", self.read("modes/manga-comic.md"))
        inv = self.read("modules/visual-inventory.md")
        self.assertIn("Core Step 0 locks", inv)
        self.assertIn("any visible undergarments", inv)
        self.assertIn("raised/parted skirt coverage", inv)
        self.assertIn("apply concrete 18+ age anchors per Step 0", inv)
        self.assertIn("- [ ] Step 0 canon & 18+ age locks complete for every character.",
                      self.read("project/panel-specs/TEMPLATE-page-01.md"))
        readme = self.read("README.md")
        self.assertIn("# grok-prompt-helper (v2.4.7)", readme)
        self.assertIn("**v2.4.6 Step 0 Trim:**", readme)

    def test_99d_linter_messages_have_no_safety_gate_wording(self):
        src = self.read("tools/lint_fence.py").lower()
        for needle in ("safety gate", "hard stop", "bypass filter"):
            self.assertNotIn(needle, src, needle)
        # 18+ age / adult anchor checks on Character: lines stay intact
        self.assertTrue(hasattr(lint, "AGE_ANCHOR"))
        self.assertTrue(hasattr(lint, "UNDERAGE_AGE"))


# --- v2.4.7 accuracy pass: targeted tests for the 4 lint_fence.py bug fixes ---
class V247LinterBugFixTests(unittest.TestCase):
    def rules(self, text, rule, level=None):
        findings, _ = lint.lint_text(text)
        return [f for f in findings if f.rule == rule and (level is None or f.level == level)]

    def standalone(self, body_lines):
        header = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
                  "Beats: P1 \"a\" -> b\nShots: P1 eye-level medium shot\n"
                  "Omitted (crop/angle/occlusion): none | Scales: none")
        return doc(header, "\n".join(body_lines))

    # 1. hedge/crowd checks run inside the segment loop (were dedented, so only the last segment was scanned)
    def test_100a_hedge_in_earlier_segment_of_collapsed_line_warns(self):
        text = self.standalone([
            "Style: clean anime linework",
            "Camera: eye-level three-quarter medium shot, framed from head to knees",
            "Scene: quiet room with a wooden chair",
            "Character: Hana, 25-year-old woman, shoulder-length brown hair, tall slender adult build  Pose: kneeling or leaning on the floor  Clothes: navy wool coat",
        ])
        self.assertTrue(self.rules(text, "NO_VISUAL_HEDGING"), "hedge in a non-final segment must warn")

    def test_100b_crowd_in_earlier_segment_of_collapsed_line_warns(self):
        text = self.standalone([
            "Style: clean anime linework",
            "Camera: high-angle wide establishing shot",
            "Scene: bare wooden hall  Character: several bystanders watching from the doorway  Atmosphere: harsh overhead light",
        ])
        self.assertTrue(self.rules(text, "NO_VAGUE_CROWD_COUNT"), "crowd phrase in a non-final segment must warn")

    def test_100c_dialogue_final_segment_does_not_leak_into_hedge_scan(self):
        text = self.standalone([
            "Style: clean anime linework",
            "Camera: eye-level three-quarter medium shot, framed from head to knees",
            "Scene: quiet room with a wooden chair",
            "Character: Hana, 25-year-old woman, shoulder-length brown hair, tall slender adult build",
            "Expression: brows raised, eyes wide, lips parted, gaze forward  Dialogue: \"Stay.\" upper left or upper right",
        ])
        self.assertEqual(self.rules(text, "NO_VISUAL_HEDGING"), [], "Dialogue: placement cue is exempt from hedging")

    # 2. SHOT_VARIETY duplicate Camera: cues on non-4-panel pages
    def _page(self, cams):
        n = len(cams)
        header = (f"Mode: Multi-Panel | Panels: {n}/{n} ({n} distinct Camera: blocks)\n"
                  "Beats: P1 \"a\" -> b\nShots: P1 ...\nOmitted (crop/angle/occlusion): none | Scales: none")
        parts = ["Style: clean manga linework", "Scene: flat rooftop", "Atmosphere: cold blue night light",
                 f"Portrait page, {n} panels (no insets) | Reading order: left-to-right | clean white gutters"]
        for i, c in enumerate(cams):
            parts += ["", f"Tier {i + 1}, full-width panel:", "Camera: " + c,
                      "Character: Ren, woman in her mid-20s, short auburn hair, amber eyes, lean athletic adult build",
                      "Clothes: charcoal hooded jacket, black fitted pants",
                      "Pose: standing center frame, torso facing the camera"]
        return doc(header, "\n".join(parts))

    def test_101a_duplicate_camera_on_three_panel_page_fails(self):
        text = self._page(["eye-level wide shot, framed from heads to boots",
                           "eye-level wide shot, framed from heads to boots",
                           "low-angle close-up, framed from head to chest"])
        self.assertTrue(self.rules(text, "SHOT_VARIETY", "ERROR"), "duplicate cue on a 3-panel page must be caught")

    def test_101b_duplicate_camera_on_six_panel_page_fails(self):
        text = self._page(["eye-level wide shot, framed from heads to boots",
                           "low-angle medium shot, framed from head to waist",
                           "high-angle wide shot, framed from heads to boots",
                           "over-the-shoulder medium shot, framed from heads to waists",
                           "low-angle medium shot, framed from head to waist",
                           "extreme close-up, tight crop on the eye"])
        self.assertTrue(self.rules(text, "SHOT_VARIETY", "ERROR"), "duplicate cue on a 6-panel page must be caught")

    def test_101c_distinct_cameras_on_three_panel_page_clean(self):
        text = self._page(["eye-level wide shot, framed from heads to boots",
                           "low-angle medium shot, framed from head to waist",
                           "extreme close-up, tight crop on the eye"])
        self.assertEqual(self.rules(text, "SHOT_VARIETY"), [])

    def test_101d_front_facing_cap_stays_four_panel_only(self):
        text = self._page(["eye-level medium shot, straight-on, framed from head to waist",
                           "low-angle medium shot, front-facing, framed from head to chest",
                           "high-angle wide shot, framed from heads to boots"])
        self.assertEqual(self.rules(text, "SHOT_VARIETY"), [], "Rule 3 front-facing cap is scoped to 4-panel pages")

    # 3. shoulders/chest/waist-to-knees crops flag cropped-out footwear, including sneakers
    def _crop(self, cam, clothes):
        return self.standalone([
            "Style: clean manga linework",
            cam,
            "Scene: rain-soaked rooftop",
            "Character: Ren, woman in her mid-20s, short auburn hair, amber eyes, lean athletic adult build",
            clothes,
            "Pose: standing center frame, torso facing the camera",
        ])

    def test_102a_shoulders_to_knees_with_sneakers_warns(self):
        text = self._crop("Camera: dynamic low-angle close shot from the side, framed from shoulders to knees",
                          "Clothes: charcoal hooded jacket, black fitted pants, white high-top sneakers")
        self.assertTrue(self.rules(text, "CROP_VISIBILITY_MISMATCH", "WARNING"))

    def test_102b_chest_and_waist_to_knees_with_boots_warn(self):
        for cam in ("Camera: eye-level medium shot, framed from chest to knees",
                    "Camera: eye-level medium shot, framed from waist to knees"):
            text = self._crop(cam, "Clothes: charcoal hooded jacket, black fitted pants, brown lace-up boots")
            self.assertTrue(self.rules(text, "CROP_VISIBILITY_MISMATCH", "WARNING"), cam)

    def test_102c_shoulders_to_boots_with_sneakers_clean(self):
        text = self._crop("Camera: dynamic low-angle full-body shot from the side, framed from shoulders to boots",
                          "Clothes: charcoal hooded jacket, black fitted pants, white high-top sneakers")
        self.assertEqual(self.rules(text, "CROP_VISIBILITY_MISMATCH"), [])

    # 4. CLOTHES_PROCESS synced with SKILL.md banned Clothes: phrases
    def test_103a_skill_banned_clothes_phrases_warn(self):
        for phrase in ("now wearing a gray coat", "no longer wearing the scarf", "shirt just pulled loose",
                       "creased from a recent fall"):
            text = self.standalone([
                "Style: clean anime linework",
                "Camera: eye-level three-quarter medium shot, framed from head to knees",
                "Scene: quiet room",
                "Character: Hana, 25-year-old woman, shoulder-length brown hair, tall slender adult build",
                "Clothes: " + phrase,
                "Pose: standing center frame, torso facing the camera",
            ])
            self.assertTrue(self.rules(text, "CLOTHES_PRESENT_STATE", "WARNING"), phrase)

    def test_103b_static_clothes_geometry_clean(self):
        text = self.standalone([
            "Style: clean anime linework",
            "Camera: eye-level three-quarter medium shot, framed from head to knees",
            "Scene: quiet room",
            "Character: Hana, 25-year-old woman, shoulder-length brown hair, tall slender adult build",
            "Clothes: gray wool coat buttoned to the collar, sleeves cuffed at the wrists",
            "Pose: standing center frame, torso facing the camera",
        ])
        self.assertEqual(self.rules(text, "CLOTHES_PRESENT_STATE"), [])


# --- v2.4.7 prop ownership: SCENE_HELD_PROP (error) + SCENE_HANDS_DUPLICATE_PROP (advisory) ---
class V247PropOwnershipTests(unittest.TestCase):
    BEDROOM = 'mother\'s bedroom on Christmas morning, wooden chair beside the bed, snow falling past the window'
    BRUSH = 'dark wooden hairbrush with gold "Tori" lettering'

    def prop_findings(self, text):
        findings, _ = lint.lint_text(text)
        return [f for f in findings if f.rule in ("SCENE_HELD_PROP", "SCENE_HANDS_DUPLICATE_PROP")]

    def standalone(self, scene, hands):
        header = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
                  "Beats: P1 \"a\" -> b\nShots: P1 eye-level medium shot\n"
                  "Omitted (crop/angle/occlusion): none | Scales: none")
        body = "\n".join([
            "Style: clean anime linework",
            "Camera: eye-level three-quarter medium shot, framed from head to knees",
            "Scene: " + scene,
            "Character: Mirabelle, 40-year-old woman, long dark hair, tall adult build",
            "Hands: " + hands,
            "Pose: standing center frame, torso facing the camera",
        ]) + "\n"
        return doc(header, body)

    def page(self, shared_scene, panel_scenes, hands_list):
        n = len(hands_list)
        header = (f"Mode: Multi-Panel | Panels: {n}/{n} ({n} distinct Camera: blocks)\n"
                  "Beats: x\nShots: x\nOmitted (crop/angle/occlusion): none | Scales: none")
        cams = ["eye-level medium shot from the side", "high-angle wide shot from above", "low-angle close-up from the left"]
        parts = ["Style: clean manga linework", "Scene: " + shared_scene, ""]
        for i, hands in enumerate(hands_list):
            parts.append(f"Panel {i + 1} position cue:")
            parts.append("Camera: " + cams[i])
            if panel_scenes[i]:
                parts.append("Scene: " + panel_scenes[i])
            parts += ["Character: Mirabelle, 40-year-old woman, long dark hair, tall adult build",
                      "Hands: " + hands,
                      "Pose: seated on frame-right, knees pointing frame-left, torso facing frame-left", ""]
        return doc(header, "\n".join(parts))

    # 1. explicit held-prop wording inside Scene: is a hard error
    def test_104a_held_in_hand_inside_scene_is_error(self):
        for phrase in ("held in hand", "held in the raised hand", "gripped in her right hand",
                       "clutched in both hands", "carried in one hand"):
            text = self.standalone(self.BEDROOM + ", single " + self.BRUSH + " " + phrase,
                                   "left hand gripping the single " + self.BRUSH)
            hits = [f for f in self.prop_findings(text) if f.rule == "SCENE_HELD_PROP"]
            self.assertTrue(hits, phrase)
            self.assertEqual(hits[0].level, "ERROR", phrase)
            code, out = run(text)
            self.assertEqual(code, 1, out)

    # 2. duplicate multi-word prop (and quoted lettering) in both Scene: and Hands:
    def test_104b_duplicate_hairbrush_in_scene_and_hands_warns(self):
        text = self.standalone(self.BEDROOM + ", " + self.BRUSH + " resting on the bed edge",
                               "right hand gripping the " + self.BRUSH + ", raised mid-swing")
        hits = [f for f in self.prop_findings(text) if f.rule == "SCENE_HANDS_DUPLICATE_PROP"]
        self.assertEqual(len(hits), 1, [(f.rule, f.msg) for f in self.prop_findings(text)])
        self.assertEqual(hits[0].level, "WARNING")
        self.assertIn("hairbrush", hits[0].msg)

    def test_104c_shared_page_scene_duplicate_warns_on_holding_panel_only(self):
        text = self.page(self.BEDROOM + ", " + self.BRUSH + " resting on the bed edge", [None, None], [
            "both hands braced on the bed edge, fingers curled for support",
            "right hand resting firmly on Tori's lower back, left hand gripping the " + self.BRUSH,
        ])
        hits = [f for f in self.prop_findings(text) if f.rule == "SCENE_HANDS_DUPLICATE_PROP"]
        self.assertEqual(len(hits), 1, [(f.rule, f.msg) for f in hits])
        self.assertIn("panel 2", hits[0].msg)

    def test_104d_panel_local_scene_override_replaces_shared_scene(self):
        # local override drops the brush -> shared Scene: is not the effective Scene: for that panel
        text = self.page(self.BEDROOM + ", " + self.BRUSH + " resting on the bed edge",
                         [None, self.BEDROOM], [
            "both hands braced on the bed edge",
            "left hand gripping the " + self.BRUSH,
        ])
        self.assertEqual(self.prop_findings(text), [])

    # 3. normal resting contact on furniture: no false positive
    def test_104e_resting_contact_on_furniture_no_false_positive(self):
        cases = [
            ("wooden chair beside the bed, oak table near the window", "both hands resting on the wooden chair; left hand flat on the oak table"),
            (self.BEDROOM, "both hands braced on the bed edge, fingers curled for support"),
            ("steel workbench, closed dented metal case resting on it", "left hand resting flat on the metal case lid"),
            ("open dented metal case on the steel workbench", "both hands resting on the near edge of the open metal case"),
            ("wooden desk with a brass desk lamp", "right hand gripping the edge of the wooden desk"),
        ]
        for scene, hands in cases:
            self.assertEqual(self.prop_findings(self.standalone(scene, hands)), [], (scene, hands))

    # 4. clean single-owner prop (only in Hands:) passes cleanly
    def test_104f_clean_single_owner_prop_passes(self):
        text = self.standalone(self.BEDROOM, "left hand gripping the single " + self.BRUSH + ", raised high")
        self.assertEqual(self.prop_findings(text), [])
        code, out = run(text)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_104g_shipped_examples_have_no_prop_findings(self):
        for name in ("EXAMPLE-page-01-spec-and-prompt.md", "EXAMPLE-action-diagonal-page.md"):
            with open(os.path.join(ROOT, "examples", name), encoding="utf-8") as fh:
                self.assertEqual(self.prop_findings(fh.read()), [], name)


class HeaderInsideFenceTests(unittest.TestCase):
    def plain_doc(self, fence=GOOD_FENCE):
        return "# fixture\n\n" + HEADER + "\n" + F + "text\n" + fence + F + "\n"

    def header_findings(self, text):
        return [x for x in lint.lint_text(text)[0] if x.rule == "HEADER_INSIDE_FENCE"]

    def test_header_entirely_inside_fence(self):
        text = doc(None, HEADER + "\n" + GOOD_FENCE)
        self.assertEqual([x.level for x in self.header_findings(text)], ["ERROR"] * 4)
        code, output = run(text)
        self.assertEqual(code, 1, output)
        self.assertIn("[HEADER_INSIDE_FENCE]", output)
        self.assertIn("[HEADER_PRESENT]", output)

    def test_repeated_header_line_inside_fence_with_valid_header_above(self):
        variants = HEADER.splitlines() + [
            "Omitted: none | Scales: none",
            "  mode: Multi-Panel | Panels: 4/4 (4 distinct Camera: blocks)",
            "BEATS: P1 doorway",
            "shots : P1 wide shot",
            "omitted (crop/angle/occlusion) : none",
        ]
        for line in variants:
            for position in ("start", "end"):
                with self.subTest(line=line, position=position):
                    fence = line + "\n" + GOOD_FENCE if position == "start" else GOOD_FENCE + line + "\n"
                    text = self.plain_doc(fence)
                    findings = self.header_findings(text)
                    self.assertEqual(len(findings), 1, text)
                    self.assertEqual(findings[0].level, "ERROR")
                    self.assertEqual(text.splitlines()[findings[0].line - 1], line)
                    self.assertNotIn("HEADER_PRESENT", [x.rule for x in lint.lint_text(text)[0]])
                    code, output = run(text)
                    self.assertEqual(code, 1, output)
                    self.assertIn("[HEADER_INSIDE_FENCE]", output)

    def test_plain_header_above_style_fence_passes(self):
        text = self.plain_doc()
        self.assertEqual(lint.lint_text(text)[0], [])
        code, output = run(text)
        self.assertEqual(code, 0, output)
        self.assertIn("0 error(s), 0 warning(s)", output)

    def test_header_words_within_prompt_fields_are_not_flagged(self):
        fence = GOOD_FENCE.replace(
            "Scene: open garage doorway, rain streaks falling outside",
            "Scene: open garage doorway, rain streaks falling outside, sign reading Mode: Auto")
        fence = fence.replace(
            "Scene: dark foam lining, a palm-sized brass compass",
            "Scene: dark foam lining, a palm-sized brass compass\nModel: not a header")
        self.assertEqual(self.header_findings(self.plain_doc(fence)), [])


# --- v2.4.7: soft-formatting / boundary fixes (plain-text header, fence boundaries, Markdown-decorated leaks) ---
class BoundaryFixTests(unittest.TestCase):
    H = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
         "Beats: P1 \"a\" -> b\nShots: P1 eye-level medium shot\n"
         "Omitted (crop/angle/occlusion): none | Scales: none")
    B = ("Style: clean anime linework\n"
         "Camera: eye-level three-quarter medium shot, framed from head to knees\n"
         "Scene: quiet kitchen\n"
         "Character: Rina, 25-year-old woman, short black hair, gray eyes, petite adult build\n"
         "Pose: standing beside the counter, shoulders level\n")

    def fence(self, body, close=True):
        return F + "text\n" + body + (F + "\n" if close else "")

    def plain(self, body=None, close=True):
        return "# fixture\n\n" + self.H + "\n\n" + self.fence(self.B if body is None else body, close)

    def rules(self, text, level="ERROR"):
        return [x.rule for x in lint.lint_text(text)[0] if x.level == level]

    def read(self, rel):
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            return fh.read()

    def test_b00_plain_control_passes_clean(self):
        self.assertEqual(lint.lint_text(self.plain())[0], [])

    def test_b01_separately_fenced_header_fails_header_present(self):
        text = "# fixture\n\n" + F + "text\n" + self.H + "\n" + F + "\n\n" + self.fence(self.B)
        self.assertIn("HEADER_PRESENT", self.rules(text))
        code, out = run(text)
        self.assertEqual(code, 1, out)

    def test_b02_style_not_first_line_fails(self):
        body = "Camera: eye-level three-quarter medium shot, framed from head to knees\n" + self.B
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(self.plain(body)))

    def test_b03_duplicate_style_fails(self):
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(self.plain(self.B + "Style: second style line\n")))

    def test_b04_leading_blank_line_before_style_ok(self):
        self.assertEqual(lint.lint_text(self.plain("\n" + self.B))[0], [])

    def test_b05_unclosed_prompt_fence_fails(self):
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(self.plain(close=False)))

    def test_b06_batch_second_prompt_missing_camera_fails(self):
        text = self.plain() + "\n" + self.H + "\n\n" + self.fence("Style: clean anime linework\nScene: quiet kitchen\n")
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(text))
        text2 = self.plain() + "\n" + self.fence("Style: clean anime linework\nScene: quiet kitchen\n")
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(text2))

    def test_b07_headed_fence_missing_style_fails(self):
        body = "Camera: eye-level three-quarter medium shot, framed from head to knees\nScene: quiet kitchen\n"
        self.assertIn("PROMPT_FENCE_BOUNDARY", self.rules(self.plain(body)))

    def test_b08_style_only_template_in_plain_doc_not_flagged(self):
        text = "# Visual Bible\n\n" + self.fence("Style: <medium, linework, palette>\n")
        self.assertNotIn("PROMPT_FENCE_BOUNDARY", self.rules(text))
        self.assertNotIn("PROMPT_FENCE_BOUNDARY", self.rules(self.read("project/visual-bible.md")))

    def test_b09_image_edit_fence_beside_prompt_not_flagged(self):
        text = self.plain() + "\n" + self.fence("Edit the attached image. Keep faces unchanged.\nChange only: her right hand.\n")
        self.assertEqual(lint.lint_text(text)[0], [])

    def test_b10_markdown_decorated_header_inside_fence_fails(self):
        for v in ("**Mode:** Single-Panel | Panels: 1/1", "- Beats: P1 x", "> Shots: P1 x",
                  "# Omitted (crop/angle/occlusion): none", "*Mode:* x", "__Beats:__ x", "1. Shots: x"):
            with self.subTest(v=v):
                self.assertIn("HEADER_INSIDE_FENCE", self.rules(self.plain(self.B + v + "\n")))

    def test_b11_operational_metadata_inside_fence_fails(self):
        for v in ("Loaded: modes/single-image.md | Code: S1-HERO", "Assuming: 3-page mini-comic",
                  "Delivered: Page 1 of 3 | Next: Page 2", "Recommended: Quality mode", "Quality mode: Image 2.0",
                  "Fix target: hand | Locked: face", "Locked: faces", "Sub-mode: Same composition, change X",
                  "Observed: traits", "Hidden/occluded: back", "Intent anchor: x", "Pages: 2",
                  "[Assumed \u2014 confirm] jacket color", "**Delivered:** x", "- Loaded: x"):
            with self.subTest(v=v):
                self.assertIn("METADATA_INSIDE_FENCE", self.rules(self.plain(self.B + v + "\n")))

    def test_b12_remix_preserve_change_and_prompt_fields_stay_legal(self):
        body = self.B.replace("Camera:", "PRESERVE: face and outfit | CHANGE: background to a beach\nCamera:", 1)
        body = body.replace("Scene: quiet kitchen", "Scene: quiet kitchen\nLocation: a house in the hills")
        self.assertEqual(lint.lint_text(self.plain(body))[0], [])

    def test_b13_docs_unwrap_headers_and_hard_breaks(self):
        for rel in ("SKILL.md", "modes/single-image.md", "examples/EXAMPLE-page-01-spec-and-prompt.md",
                    "examples/EXAMPLE-action-diagonal-page.md", "project/prompts/TEMPLATE-page-01-prompt.md"):
            lines = self.read(rel).split("\n")
            idx = [i for i, l in enumerate(lines) if l.startswith("Mode: ") and "Panels:" in l]
            self.assertTrue(idx, rel)
            for i in idx:
                with self.subTest(rel=rel, line=i + 1):
                    self.assertFalse(lines[i - 1].lstrip().startswith(F), rel + ": header still fenced")
                    for j in (i, i + 1, i + 2):
                        self.assertTrue(lines[j].endswith("  "), f"{rel}:{j + 1} lacks Markdown hard break")
                    self.assertTrue(lines[i + 3].startswith("Omitted"), rel)
        skill = self.read("SKILL.md")
        self.assertIn("Image-Edit Mode is exempt", skill)
        self.assertIn("a full prompt fence starts at " + F[:1] + "Style:" + F[:1], skill)

    def test_b14_mode_files_reserve_fences_for_prompts(self):
        single = self.read("modes/single-image.md")
        manga = self.read("modes/manga-comic.md")
        self.assertEqual(single.count(F), 2, "mode S should keep only the one prompt fence")
        self.assertEqual(manga.count(F), 0, "mode M planning outlines should be plain text")
        self.assertNotIn("PRESERVE: <brief kept traits>", single)
        self.assertIn("Story beats: 1 <beat>", manga)
        self.assertNotIn("\nBeats: 1 <beat>", manga)
        self.assertIn("Layouts: Page 1 <code>", manga)
        self.assertIn("omitting the Turn-1 outline", manga)


# --- v2.4.7 Turn-1 leak checks: lower-body crop + Expression:, placeholder regression, shared Scene garment ---
class V247Turn1LeakTests(unittest.TestCase):
    H = ("Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)\n"
         "Beats: P1 \"a\" -> a · P2 \"b\" -> b\nShots: P1 low side shot · P2 eye-level medium shot\n"
         "Omitted (crop/angle/occlusion): none | Scales: none")
    ROOM = "modest bedroom on Christmas morning, soft daylight from a window, wooden armless chair in the center"

    def page(self, cam1, extra1="", shared=None, p2_clothes="green cotton pajama top with pink teddy bears",
             p2_extra=""):
        shared = self.ROOM if shared is None else shared
        body = (
            "Style: clean manga linework\n\nScene: " + shared + "\n\nAtmosphere: soft morning light\n\n"
            "Portrait page, 2 panels | Reading order: left-to-right | clean white gutters\n\n"
            "Top tier, wide panel:\nCamera: " + cam1 + "\n"
            "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
            "Clothes: green cotton pajama top with pink teddy bears\n"
            "Pose: standing beside the chair, torso upright, weight even on both feet\n" + extra1 + "\n"
            "Bottom tier, wide panel:\nCamera: eye-level medium shot from the side, framed from head to knees\n"
            "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
            "Clothes: " + p2_clothes + "\n"
            "Expression: brows level, eyes calm, mouth closed, gaze toward the window\n"
            "Pose: seated on the chair, torso upright, knees together\n" + p2_extra)
        return doc(self.H, body)

    def hits(self, text, rule):
        findings, _ = lint.lint_text(text)
        return [f for f in findings if f.rule == rule]

    EXPR = "Expression: brows drawn together, eyes averted downward, lips pressed together, gaze down\n"

    # 1. lower-body-only crop + Expression:
    def test_t1_lower_body_crops_with_expression_are_errors(self):
        for cam in ("low side medium-wide shot, framed from waist to floor",
                    "low side shot, framed from waist to knees",
                    "low side shot, framed waist-to-knees",
                    "low side shot, framed waist-to-floor",
                    "low shot, framed waist down",
                    "tight close-up on hips and upper thighs",
                    "close shot on hips and thighs",
                    "low shot framed on lower legs",
                    "low ankle crop",
                    "low-angle medium shot from floor level, framed on legs and pooled bottoms",
                    "low shot, framed from knees to floor",
                    "low shot framed on feet and ankles"):
            with self.subTest(cam=cam):
                errs = self.hits(self.page(cam, self.EXPR), "LOWER_BODY_CROP_EXPRESSION")
                self.assertEqual(len(errs), 1, cam)
                self.assertEqual(errs[0].level, "ERROR")
        code, out = run(self.page("low side medium-wide shot, framed from waist to floor", self.EXPR))
        self.assertEqual(code, 1, out)
        self.assertIn("LOWER_BODY_CROP_EXPRESSION", out)

    def test_t1_normal_shots_with_expression_no_false_positive(self):
        for cam in ("eye-level medium shot, framed from head to mid-thigh",
                    "eye-level wide shot, framed from head to floor",
                    "moderate low-angle full-body shot, framed full body",
                    "full body shot from the side",
                    "high three-quarter angle over the lap, framed from shoulders to knees",
                    "eye-level shot, framed from waist up",
                    "overhead shot from head to lower legs",
                    "eye-level shot, framed from face to knees"):
            with self.subTest(cam=cam):
                self.assertEqual(self.hits(self.page(cam, self.EXPR), "LOWER_BODY_CROP_EXPRESSION"), [], cam)

    def test_t1_lower_body_crop_without_expression_passes(self):
        self.assertEqual(self.hits(self.page("low side shot, framed from waist to floor"),
                                   "LOWER_BODY_CROP_EXPRESSION"), [])
        self.assertEqual(self.hits(self.page("low side shot, framed from waist to floor", "Expression:\n"),
                                   "LOWER_BODY_CROP_EXPRESSION"), [])

    # 2. non-visibility placeholder regression
    def test_t2_expression_not_visible_is_error(self):
        for val in ("not visible", "none visible", "hidden", "obscured", "n/a", "none"):
            with self.subTest(val=val):
                errs = self.hits(self.page("eye-level medium shot, framed from head to knees",
                                           "Expression: " + val + "\n"), "NO_NON_VISIBILITY_PLACEHOLDER")
                self.assertTrue(errs, val)
                self.assertTrue(all(e.level == "ERROR" for e in errs))

    # 3. removed garment in shared Scene:
    POOLED = ROOM + ", green pajama bottoms with pink teddy bears pooled on the floor beside the chair"
    BARE = "green cotton pajama top with pink teddy bears, bare from the waist down"

    def test_t3_shared_scene_floor_garment_with_bare_panel_warns(self):
        for shared in (self.POOLED,
                       self.ROOM + ", blue jeans lying on the carpet",
                       self.ROOM + ", a red skirt in a soft heap on the floor",
                       self.ROOM + ", a gray jacket lying on the floor"):
            with self.subTest(shared=shared):
                w = self.hits(self.page("eye-level medium shot", shared=shared, p2_clothes=self.BARE),
                              "SHARED_SCENE_REMOVED_GARMENT")
                self.assertEqual(len(w), 1, shared)
                self.assertEqual(w[0].level, "WARNING")
        # warning only: exit code stays PASS
        code, out = run(self.page("eye-level medium shot", shared=self.POOLED, p2_clothes=self.BARE))
        self.assertEqual(code, 0, out)

    def test_t3_no_false_positive(self):
        cases = {
            "normal room, bare panel": dict(shared=self.ROOM, p2_clothes=self.BARE),
            "floor garment but no bare/lowered panel": dict(shared=self.POOLED),
            "non-garment on floor": dict(shared=self.ROOM + ", a stack of books pooled on the floor",
                                         p2_clothes=self.BARE),
            "garment not on floor": dict(shared=self.ROOM + ", green pajama bottoms folded on the chair",
                                         p2_clothes=self.BARE),
        }
        for name, kw in cases.items():
            with self.subTest(case=name):
                self.assertEqual(self.hits(self.page("eye-level medium shot", **kw),
                                           "SHARED_SCENE_REMOVED_GARMENT"), [], name)
        # garment only in a panel-local Scene: is fine
        t = self.page("eye-level medium shot", p2_clothes=self.BARE,
                      p2_extra="").replace("Bottom tier, wide panel:\nCamera:",
                                           "Bottom tier, wide panel:\nScene: green pajama bottoms pooled on the floor\nCamera:")
        self.assertNotEqual(t, self.page("eye-level medium shot", p2_clothes=self.BARE))
        self.assertEqual(self.hits(t, "SHARED_SCENE_REMOVED_GARMENT"), [])

    def test_t3_standalone_prompt_not_flagged(self):
        header = ("Mode: Single-Panel | Panels: 1/1 (1 distinct Camera: block)\n"
                  "Beats: P1 \"a\" -> b\nShots: P1 eye-level medium shot\n"
                  "Omitted (crop/angle/occlusion): none | Scales: none")
        body = ("Style: clean manga linework\n"
                "Camera: eye-level medium shot, framed from head to knees\n"
                "Scene: " + self.POOLED + "\n"
                "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
                "Clothes: " + self.BARE + "\n"
                "Pose: standing beside the chair, torso upright\n")
        self.assertEqual(self.hits(doc(header, body), "SHARED_SCENE_REMOVED_GARMENT"), [])

    def test_t4_shipped_examples_stay_clean(self):
        for rel in ("examples/EXAMPLE-page-01-spec-and-prompt.md", "examples/EXAMPLE-action-diagonal-page.md"):
            code, out = run_file(os.path.join(ROOT, rel))
            self.assertEqual(code, 0, out)
            self.assertIn("0 error(s), 0 warning(s)", out)


# --- v2.4.7 consensus additions: OMITTED_FIELD_PRESENT, LITERAL_OMIT_TAG_IN_FENCE, SCENE_BARE_ANATOMY ---
class V247OmitAndBareSceneTests(unittest.TestCase):
    def header(self, omitted, mode="Multi-Panel", n=2):
        return (f"Mode: {mode} | Panels: {n}/{n} ({n} distinct Camera: block{'s' if n != 1 else ''})\n"
                "Beats: P1 \"a\" -> a · P2 \"b\" -> b\nShots: P1 low shot · P2 eye-level medium shot\n"
                f"Omitted (crop/angle/occlusion): {omitted} | Scales: none")

    P1_TWO = ("Top tier, wide panel:\n"
              "Camera: low-angle medium shot from floor level, framed on legs and pooled bottoms\n"
              "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
              "Clothes: green pajama top, lower body bare\n"
              "Pose: standing beside the bed, bare legs close together\n"
              "Character: stern father figure, man in his 50s, grey-streaked dark hair\n"
              "Clothes: dark robe over pajamas\n"
              "Pose: seated on the edge of the bed, knees apart\n")
    P2_TWO = ("Bottom tier, wide panel:\n"
              "Camera: eye-level three-quarter side view, framed from heads to knees\n"
              "Character: stern father figure, man in his 50s, grey-streaked dark hair\n"
              "Clothes: dark robe over pajamas\n"
              "Expression: calm stern face, brows level, mouth firm, eyes down\n"
              "Pose: seated on frame-right, torso upright\n"
              "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
              "Clothes: green pajama top, lower body bare\n"
              "{olivia_expr}"
              "Pose: bent forward over his lap, hips raised, head turned down\n")
    OLIVIA_EXPR = "Expression: eyes squeezed shut, brows drawn together, clear red blush across cheeks\n"

    def page(self, omitted, p1=None, p2=None, olivia_expr=None, shared="quiet bedroom, wooden bed, soft lamp light"):
        p2 = self.P2_TWO if p2 is None else p2
        p2 = p2.replace("{olivia_expr}", self.OLIVIA_EXPR if olivia_expr is None else olivia_expr)
        body = ("Style: clean manga linework\n\nScene: " + shared + "\n\nAtmosphere: soft lamp light\n\n"
                "Portrait page, 2 panels | Reading order: left-to-right | clean white gutters\n\n"
                + (self.P1_TWO if p1 is None else p1) + "\n" + p2)
        return doc(self.header(omitted), body)

    def hits(self, text, rule):
        findings, _ = lint.lint_text(text)
        return [f for f in findings if f.rule == rule]

    # OMITTED_FIELD_PRESENT
    def test_o1_whole_panel_omit_expression_present_is_error(self):
        t = self.page("P1 upper bodies and faces (low crop) [omit Expression:]")
        t = t.replace("Pose: standing beside the bed, bare legs close together\n",
                      "Expression: pale, eyes wide, lips pressed\nPose: standing beside the bed, bare legs close together\n", 1)
        errs = self.hits(t, "OMITTED_FIELD_PRESENT")
        self.assertEqual(len(errs), 1, errs)
        self.assertEqual(errs[0].level, "ERROR")
        code, out = run(t)
        self.assertEqual(code, 1, out)

    def test_o2_whole_panel_omit_respected_passes(self):
        self.assertEqual(self.hits(self.page("P1 upper bodies and faces (low crop) [omit Expression:]"),
                                   "OMITTED_FIELD_PRESENT"), [])

    def test_o3_named_character_scope_flags_only_that_character(self):
        errs = self.hits(self.page("P2 Olivia\u2019s face (angle, hair fall) [omit Expression:]"), "OMITTED_FIELD_PRESENT")
        self.assertEqual(len(errs), 1)
        self.assertIn("for Olivia", errs[0].msg)
        # Olivia's Expression removed: father's Expression in the same panel must not be flagged
        self.assertEqual(self.hits(self.page("P2 Olivia's face (angle, hair fall) [omit Expression:]", olivia_expr=""),
                                   "OMITTED_FIELD_PRESENT"), [])

    def test_o4_named_character_not_in_panel_skips(self):
        self.assertEqual(self.hits(self.page("P2 Mara's face (angle) [omit Expression:]"), "OMITTED_FIELD_PRESENT"), [])

    def test_o5_other_fields_and_case_insensitive(self):
        t = self.page("P1 legs (crop) [OMIT hands:]")
        t = t.replace("Pose: seated on the edge of the bed, knees apart\n",
                      "Hands: right hand holding a hairbrush\nPose: seated on the edge of the bed, knees apart\n", 1)
        errs = self.hits(t, "OMITTED_FIELD_PRESENT")
        self.assertEqual(len(errs), 1)
        self.assertIn("Hands:", errs[0].msg)

    def test_o6_single_panel_panel_less_tag(self):
        header = self.header("face (crop) [omit Expression:]", mode="Single-Panel", n=1)
        body = ("Style: clean manga linework\n"
                "Camera: low shot, framed from waist to floor\n"
                "Scene: wooden floorboards\n"
                "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
                "Clothes: green pajama top, lower body bare\n"
                "Expression: eyes wide, lips pressed\n"
                "Pose: standing, weight even on both feet\n")
        self.assertEqual(len(self.hits(doc(header, body), "OMITTED_FIELD_PRESENT")), 1)
        self.assertEqual(self.hits(doc(header, body.replace("Expression: eyes wide, lips pressed\n", "")),
                                   "OMITTED_FIELD_PRESENT"), [])

    def test_o7_panel_less_tag_on_multi_panel_skips(self):
        self.assertEqual(self.hits(self.page("faces (crop) [omit Expression:]"), "OMITTED_FIELD_PRESENT"), [])

    def test_o8_real_val_run_1_page_2(self):
        path = "/workspace/v247-release/val-extract/val-run-1-page2.md"
        if not os.path.exists(path):
            self.skipTest("validation capture not present")
        with open(path, encoding="utf-8") as fh:
            findings, _ = lint.lint_text(fh.read())
        om = [f for f in findings if f.rule == "OMITTED_FIELD_PRESENT"]
        self.assertEqual(len(om), 1)
        self.assertIn("for Olivia", om[0].msg)
        self.assertTrue(any(f.rule == "SCENE_BARE_ANATOMY" for f in findings))

    # LITERAL_OMIT_TAG_IN_FENCE
    def test_l1_literal_tag_inside_fence_is_error(self):
        t = self.page("none", olivia_expr="[omit Expression:]\n")
        errs = self.hits(t, "LITERAL_OMIT_TAG_IN_FENCE")
        self.assertEqual(len(errs), 1)
        self.assertEqual(errs[0].level, "ERROR")
        t2 = self.page("none").replace("Pose: bent forward over his lap", "Pose: [omit Pose:] bent forward over his lap")
        self.assertEqual(len(self.hits(t2, "LITERAL_OMIT_TAG_IN_FENCE")), 1)

    def test_l2_header_tag_and_quoted_text_not_flagged(self):
        self.assertEqual(self.hits(self.page("P1 faces (crop) [omit Expression:]"), "LITERAL_OMIT_TAG_IN_FENCE"), [])
        t = self.page("none", shared='classroom chalkboard with "[omit Expression:]" written in chalk')
        self.assertEqual(self.hits(t, "LITERAL_OMIT_TAG_IN_FENCE"), [])

    # SCENE_BARE_ANATOMY
    def test_s1_bare_anatomy_in_scene_warns(self):
        for phrase in ("bare skin", "bare legs", "bare hips", "bare thighs", "bare backside", "bare buttocks",
                       "bare butt", "naked backside", "naked butt", "exposed skin"):
            with self.subTest(phrase=phrase):
                w = self.hits(self.page("none", shared=f"bedroom, {phrase} of the figure near the bed"),
                              "SCENE_BARE_ANATOMY")
                self.assertEqual(len(w), 1, phrase)
                self.assertEqual(w[0].level, "WARNING")
        # panel-local Scene:
        t = self.page("none").replace("Bottom tier, wide panel:\n",
                                      "Bottom tier, wide panel:\nScene: bare skin of the naked backside, hairbrush contact\n")
        self.assertEqual(len(self.hits(t, "SCENE_BARE_ANATOMY")), 1)

    def test_s2_bare_alone_and_quoted_no_false_positive(self):
        for shared in ("bare wooden floor, bare wall, a bare bulb overhead, bare branches past the window",
                       "bedroom with a poster reading \"bare skin\" on the wall",
                       "bedroom with a sign reading \u201cbare legs\u201d"):
            with self.subTest(shared=shared):
                self.assertEqual(self.hits(self.page("none", shared=shared), "SCENE_BARE_ANATOMY"), [], shared)
        # bare anatomy in Clothes:/Pose: is not a Scene: issue
        self.assertEqual(self.hits(self.page("none"), "SCENE_BARE_ANATOMY"), [])

    def test_s3_shared_scene_garment_single_panel_noop(self):
        header = self.header("none", mode="Single-Panel", n=1)
        body = ("Style: clean manga linework\n"
                "Camera: eye-level medium shot, framed from head to knees\n"
                "Scene: modest bedroom, green pajama bottoms pooled on the floor beside the chair\n"
                "Character: Olivia, 25-year-old woman, long jet-black hair, adult build\n"
                "Clothes: green pajama top, bare from the waist down\n"
                "Pose: standing beside the chair, torso upright\n")
        self.assertEqual(self.hits(doc(header, body), "SHARED_SCENE_REMOVED_GARMENT"), [])


class V247HoistedCharacterTests(unittest.TestCase):
    RULE = "HOISTED_CHARACTER_ABOVE_PANELS"
    CHAR = "Character: Mara, adult woman, late 20s, short black hair, gray eyes"
    LAYOUT = "Portrait page, 2 panels | Reading order: left-to-right | clean white gutters"

    def setUp(self):
        with open(EXAMPLE, encoding="utf-8") as fh:
            self.example = fh.read()

    def header(self, mode="Multi-Panel", n=2):
        return (f"Mode: {mode} | Panels: {n}/{n}\n"
                "Beats: P1 arrival; P2 departure\nShots: P1 wide shot; P2 close-up\n"
                "Omitted (crop/angle/occlusion): none | Scales: none")

    def body(self, before="", before_layout=""):
        return ("Style: clean manga linework\n"
                + before_layout
                + self.LAYOUT + "\n"
                + before
                + "\nTop tier, wide panel:\n"
                + "Camera: eye-level wide shot, framed full body\n"
                + self.CHAR + "\n"
                + "Clothes: yellow rain jacket\n"
                + "Pose: standing facing the viewer\n"
                + "\nBottom tier, wide panel:\n"
                + "Camera: overhead close-up of a brass compass resting on dark foam\n"
                + "Scene: dark foam lining\n")

    def hits(self, text):
        findings, _ = lint.lint_text(text)
        return [f for f in findings if f.rule == self.RULE]

    def test_h1_character_above_layout_is_error(self):
        t = doc(self.header(), self.body(before_layout=self.CHAR + "\n"))
        errs = self.hits(t)
        self.assertEqual(len(errs), 1)
        self.assertEqual(errs[0].level, "ERROR")
        self.assertIn("each visible panel", errs[0].msg)
        code, out = run(t)
        self.assertEqual(code, 1, out)
        self.assertIn(self.RULE, out)

    def test_h2_character_between_layout_and_first_panel_is_error(self):
        errs = self.hits(doc(self.header(), self.body(before=self.CHAR + "\n")))
        self.assertEqual(len(errs), 1)

    def test_h3_all_character_fields_hoisted_are_errors(self):
        for field in ("Character:", "Clothes:", "Hands:", "Expression:", "Pose:"):
            with self.subTest(field=field):
                errs = self.hits(doc(self.header(), self.body(before=field + " shared description\n")))
                self.assertEqual(len(errs), 1)
                self.assertEqual(errs[0].level, "ERROR")

    def test_h4_hoisted_block_without_evidence_header_is_error(self):
        body = self.body(before_layout=self.CHAR + "\n")
        self.assertEqual(len(self.hits(doc(None, body))), 1)
        # A compressed page may also share one camera across all panels.
        compressed = body.replace("Camera: overhead close-up of a brass compass resting on dark foam\n", "")
        self.assertEqual(len(self.hits(doc(None, compressed))), 1)

    def test_h5_hoisted_block_with_header_but_no_layout_is_error(self):
        body = "Style: clean manga linework\n" + self.CHAR + "\nCamera: eye-level wide shot\n"
        self.assertEqual(len(self.hits(doc(self.header(), body))), 1)

    def test_h6_collapsed_fence_detects_order_within_line(self):
        bad = "Style: clean manga linework " + self.CHAR + " Camera: wide shot Camera: close-up\n"
        good = "Style: clean manga linework Camera: wide shot " + self.CHAR + " Camera: close-up\n"
        self.assertEqual(len(self.hits(doc(self.header(), bad))), 1)
        self.assertEqual(self.hits(doc(self.header(), good)), [])

    def test_h7_characters_inside_panels_pass(self):
        for t in (doc(self.header(), self.body()), self.example):
            self.assertEqual(self.hits(t), [])
        code, out = run(self.example)
        self.assertEqual(code, 0, out)

    def test_h8_standalone_single_image_passes(self):
        with open(os.path.join(ROOT, "modes", "single-image.md"), encoding="utf-8") as fh:
            findings, count = lint.lint_text(fh.read())
        self.assertGreaterEqual(count, 1)
        self.assertEqual(findings, [])
        body = ("Style: clean manga linework\n"
                "Camera: eye-level medium shot, framed from head to knees\n"
                "Scene: open garage doorway\n"
                + self.CHAR + "\nClothes: yellow rain jacket\nPose: standing facing the viewer\n")
        code, out = run(doc(self.header("Single-Panel", 1), body))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.hits(doc(None, body)), [])
        # Even a misplaced standalone field must not trigger this multi-panel-only rule.
        misplaced = "Style: clean manga linework\n" + self.CHAR + "\nCamera: eye-level wide shot\n"
        self.assertEqual(self.hits(doc(self.header("Single-Panel", 1), misplaced)), [])
        self.assertEqual(self.hits(doc(None, misplaced)), [])

    def test_h9_quoted_shared_text_and_outside_locks_are_ignored(self):
        body = self.body(before='Atmosphere: wall sign reading "Character: Mara"\n')
        outside = F + "text\n" + self.CHAR + "\n" + F + "\n\n"
        self.assertEqual(self.hits(outside + doc(None, body)), [])

    def test_h10_hoisted_check_is_listed(self):
        self.assertIn(self.RULE, lint.RULES)
        code, out = run(self.example)
        checked = [line for line in out.splitlines() if line.strip().startswith("checked:")]
        self.assertTrue(checked and self.RULE in checked[0], out)



    def test_o9_named_omit_single_char_block_does_not_flag_other_character(self):
        # Foreground character face omitted while only background character has a Character: block.
        prompt = (
            "Mode: Multi-Panel | Panels: 2/2 (2 distinct Camera: blocks)\n"
            'Beats: P1 "setup" -> establish · P2 "over shoulder" -> Juno reacts\n'
            "Shots: P1 eye-level 3/4 medium · P2 over-the-shoulder medium on Juno\n"
            "Omitted (crop/angle/occlusion): P2 Mara face (OTS foreground occlusion) [omit Expression:] | Scales: none\n"
            "```text\n"
            "Style: clean anime cel shading\n"
            "Scene: brick alleyway, iron fire escape, wet cobblestones\n"
            "Atmosphere: cool overcast daylight\n"
            "Portrait page, 2 panels | Reading order: left-to-right | clean white gutters, thick black borders, no blending between panels | top tier: one full-width medium panel | bottom tier: one full-width medium panel\n\n"
            "Top tier, wide panel:\n"
            "Camera: eye-level 3/4 medium shot, heads to mid-thigh\n"
            "Character: Mara, 24-year-old woman, short black bob, silver ear cuff\n"
            "Clothes: yellow cotton rain jacket, black cargo pants\n"
            "Hands: empty at sides\n"
            "Expression: brows level, mouth closed, gaze right\n"
            "Pose: standing at frame-left facing frame-right\n\n"
            "Bottom tier, wide panel:\n"
            "Camera: over-the-shoulder medium shot past Mara dark shoulder onto Juno\n"
            "Character: Juno, 26-year-old woman, braided auburn hair, oval glasses\n"
            "Clothes: gray wool sweater, dark blue jeans\n"
            "Hands: both hands gripping a folded map at chest height\n"
            "Expression: brows raised, eyes wide, lips parted, gaze toward camera\n"
            "Pose: standing at frame-right facing frame-left behind Mara dark foreground shoulder\n"
            "```\n"
        )
        findings, _ = lint.lint_text(prompt)
        omit_errs = [f for f in findings if f.rule == "OMITTED_FIELD_PRESENT"]
        self.assertEqual(omit_errs, [], f"Unexpected OMITTED_FIELD_PRESENT: {omit_errs}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
