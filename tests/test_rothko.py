"""Stdlib unittest suite: python3 -m unittest discover -s tests -v"""
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from rothko.captions import build_cues, to_srt
from rothko.cli import main
from rothko.edl import build_shots
from rothko.models import Episode, Segment
from rothko.script_check import check_episode
from rothko.thumbnail import make_thumbnail_svg
from rothko.timing import analyze_episode, estimate_seconds, fmt_yt

ROOT = Path(__file__).resolve().parent.parent
PILOT = ROOT / "examples" / "arvette_pilot.json"


def pilot() -> Episode:
    return Episode.load(PILOT)


class TimingTests(unittest.TestCase):
    def test_pilot_segments_in_reference_window(self):
        a = analyze_episode(pilot())
        self.assertTrue(all(s["in_range"] for s in a["segments"]),
                        [s for s in a["segments"] if not s["in_range"]])

    def test_word_rate(self):
        self.assertAlmostEqual(estimate_seconds("word " * 142), 60.0, places=1)

    def test_chapter_format(self):
        self.assertEqual(fmt_yt(49), "0:49")
        self.assertEqual(fmt_yt(605), "10:05")


class ScriptCheckTests(unittest.TestCase):
    def test_pilot_has_no_errors(self):
        errors = [i for i in check_episode(pilot()) if i.level == "ERROR"]
        self.assertEqual(errors, [])

    def test_banned_hype_is_error(self):
        ep = Episode("T", "listicle", "ARVETTE", [
            Segment("1", "Trap", "Smash that like button now for trap one in 2021. " * 20,
                    source="x")])
        self.assertTrue(any(i.code == "P13-HYPE" for i in check_episode(ep)))

    def test_missing_source_warns(self):
        ep = Episode("T", "listicle", "ARVETTE", [
            Segment("1", "Trap", "In 2021 a watch sold for $500 in Geneva. " * 20)])
        self.assertTrue(any(i.code == "P07-SOURCE-FIELD" for i in check_episode(ep)))


class EdlTests(unittest.TestCase):
    def test_shots_bounded_and_rotating(self):
        shots = build_shots(pilot())
        durs = [s["duration_s"] for s in shots]
        self.assertLessEqual(max(durs), 6.0, durs)
        self.assertGreaterEqual(min(durs), 1.8, durs)
        for prev, cur in zip(shots, shots[1:]):
            self.assertNotEqual(prev["shot_type"], cur["shot_type"],
                                (prev["shot"], cur["shot"]))

    def test_shots_reconstruct_every_segment(self):
        # Regression: the tail-merge once duplicated the penultimate
        # chunk and dropped a sentence. Joined shot narration must
        # reproduce each segment's script word-for-word, in order.
        ep = pilot()
        shots = build_shots(ep)
        for seg in ep.segments:
            joined = " ".join(s["narration"] for s in shots if s["segment"] == seg.title)
            self.assertEqual(" ".join(joined.split()), " ".join(seg.narration.split()))

    def test_first_shot_of_segment_carries_title(self):
        shots = build_shots(pilot())
        firsts = [s for s in shots if s["on_screen_text"]]
        self.assertEqual(len(firsts), 8)


class CaptionTests(unittest.TestCase):
    def test_srt_monotonic_and_numbered(self):
        srt = to_srt(build_cues(pilot()))
        self.assertTrue(srt.startswith("1\n00:00:00,000"))
        self.assertIn(" --> ", srt)


class ThumbnailTests(unittest.TestCase):
    def test_svg_is_valid_xml_with_channel(self):
        svg = make_thumbnail_svg(["FAKE", "ROLEX", "EXPOSED"], accent_word="FAKE")
        ET.fromstring(svg)  # parses
        self.assertIn("ARVETTE", svg)
        self.assertIn("#f5c542", svg)


class BuildIntegrationTests(unittest.TestCase):
    def test_cli_build_outputs_every_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            rc = main(["build", str(PILOT), "--out", tmp,
                       "--thumbnail", "FAKE\\nROLEX\\nEXPOSED"])
            self.assertEqual(rc, 0)
            for name in ("shotlist.csv", "captions.srt", "chapters.txt",
                         "render.sh", "thumbnail.svg", "timing.json",
                         "qc_report.md"):
                self.assertTrue((Path(tmp) / name).exists(), name)
            chapters = (Path(tmp) / "chapters.txt").read_text().splitlines()
            self.assertTrue(chapters[0].startswith("0:00"))
            render = (Path(tmp) / "render.sh").read_text()
            self.assertIn("loudnorm=I=-16", render)
            self.assertIn("zoompan", render)


class ServerTests(unittest.TestCase):
    def test_slugify_and_manifest(self):
        from rothko.server import load_manifest, slugify
        self.assertEqual(slugify("The $7,000 Fake Rolex!"), "the-7-000-fake-rolex")
        manifest = load_manifest()
        self.assertEqual(manifest["name"], "arvette-video-tool")
        self.assertIn("/api/build", str(manifest["http_api"]))

    def test_build_from_payload_for_other_agents(self):
        from rothko.server import build_from_payload
        data = json.loads(PILOT.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            result = build_from_payload({"episode": data}, base_out=Path(tmp))
            self.assertTrue(result["ok"])
            self.assertEqual(result["total_words"], 841)
            self.assertTrue(result["chapters"][0].startswith("0:00"))
            self.assertTrue((Path(tmp) / result["slug"] / "shotlist.csv").exists())


if __name__ == "__main__":
    unittest.main()
