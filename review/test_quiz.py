"""Run from the repository root with python3 -m unittest discover -s review."""
from pathlib import Path
import re
import subprocess
import sys
import unittest

from quiz import DECK, read_deck

ROOT = DECK.parent.parent


class StudyChecks(unittest.TestCase):
    def run_quiz(self, *args, answers="", status=0):
        result = subprocess.run(
            [sys.executable, str(DECK.with_name("quiz.py")), *args],
            input=answers, text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_deck_matches_browser_keys(self):
        browser = DECK.with_name("README.md").read_text(encoding="utf-8")
        keys = re.findall(r"</summary>\s*(?:\*\*)?([ABC])\.", browser)
        self.assertEqual(keys, [card.answer for card in read_deck()])
        self.assertEqual(DECK.read_text(encoding="utf-8").splitlines()[:5], [
            "#separator:Tab", "#html:true", "#tags column:3",
            "#notetype:Basic", "#deck:Linux+ XK0-006",
        ])

    def test_all_chapters_have_cards(self):
        tags = {tag for card in read_deck() for tag in card.tags}
        for chapter in (ROOT / "chapters").glob("[0-9][0-9]-*.md"):
            self.assertIn("chapter_" + chapter.name[:2], tags)

    def test_local_markdown_links(self):
        headings = {}
        for page in ROOT.rglob("*.md"):
            content = page.read_text(encoding="utf-8")
            titles = re.findall(r"^#{1,6} (.+)$", content, re.M)
            headings[page] = {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}
        for page in headings:
            for link in re.findall(r"\]\(([^\s)]+)\)", page.read_text(encoding="utf-8")):
                if "://" in link or link.startswith("mailto:"):
                    continue
                path, _, anchor = link.partition("#")
                target = (page.parent / path).resolve() if path else page
                with self.subTest(page=page.name, link=link):
                    self.assertTrue(target.exists(), link)
                    if anchor:
                        self.assertIn(anchor, headings.get(target, set()))

    def test_invalid_input_then_retry(self):
        output = self.run_quiz("--ids", "chapter_01-01", "scheduling-02",
                               answers="ab\na\nb\ny\nb\n")
        self.assertIn("Type one letter", output)
        self.assertIn("First round score: 1/2", output)
        self.assertIn("Missed IDs: chapter_01-01\n", output)
        self.assertIn("Retry score: 1/1", output)
        self.assertEqual(output.count("[scheduling-02]"), 1)

    def test_replay_command_tracks_remaining_misses(self):
        output = self.run_quiz("--ids", "chapter_01-01", "scheduling-02",
                               answers="a\na\ny\nb\na\n")
        commands = re.findall(r"python3 review/quiz.py --ids (.+)", output)
        self.assertEqual(commands, ["chapter_01-01 scheduling-02", "scheduling-02"])
        replay = self.run_quiz("--ids", *commands[-1].split(), answers="b\n")
        self.assertIn("First round score: 1/1", replay)
        self.assertNotIn("--ids", replay)

    def test_perfect_round(self):
        output = self.run_quiz("--ids", "chapter_01-01", answers="b\n")
        self.assertIn("First round score: 1/1", output)
        self.assertNotIn("Retry", output)

    def test_seed_and_topic(self):
        args = ("--seed", "7", "--topic", "dns_shift", "--count", "2")
        output = self.run_quiz(*args, answers="A\nA\nn\n")
        self.assertEqual(output, self.run_quiz(*args, answers="A\nA\nn\n"))
        self.assertEqual(output.count("[dns_shift-"), 2)

    def test_invalid_selection(self):
        for args in [("--count", "0"), ("--topic", "bogus"), ("--ids", "missing")]:
            self.run_quiz(*args, status=2)
