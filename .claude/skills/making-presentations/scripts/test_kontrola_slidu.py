"""Tests for kontrola-slidu.py: python3 test_kontrola_slidu.py (or python3 -m unittest).

fixtures/text: one slide per text check with one deliberate failure, cisty.html clean
(it also hides failures in <script>, <style> and <aside>, which must not be reported),
rozbity.html is broken HTML that must not crash. fixtures/render: the same for --render,
run only when Playwright is importable.
"""
import importlib.util
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "kontrola-slidu.py")
FIX = os.path.join(HERE, "fixtures")

spec = importlib.util.spec_from_file_location("kontrola_slidu", SCRIPT)
ks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ks)

try:
    import playwright  # noqa: F401
    HAS_PW = True
except ImportError:
    HAS_PW = False


def run(*args):
    r = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    found = {}
    for line in r.stdout.splitlines():
        m = re.match(r"KONTROLA ([^:]+): (.*)", line)
        if m:
            found.setdefault(m.group(1), []).append(m.group(2))
    return r, found


def text(html, tecka=False):
    return ks.kontrola_textu("t", ks.rozeber(html), tecka)


class TextChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r, cls.found = run(os.path.join(FIX, "text"))

    def expect(self, slide, word):
        got = self.found.get(slide, [])
        self.assertEqual(len(got), 1, f"{slide}: {got}")
        self.assertIn(word, got[0])

    def test_exit_and_summary(self):
        self.assertEqual(self.r.returncode, 1, self.r.stderr)
        self.assertIn("Slidů: 12", self.r.stdout)

    def test_clean_and_broken(self):
        self.assertNotIn("cisty", self.found)
        self.assertNotIn("rozbity", self.found)

    def test_each_failure(self):
        self.expect("predlozka", "za „v“")
        self.expect("jednotka", "„kWp“")
        self.expect("uvozovky", "uvozovky")
        self.expect("pomlcka", "pomlčka")
        self.expect("spojovnik", "spojovník")
        self.expect("tecka", "tečka")
        self.expect("zavorka", "zástupný text")
        self.expect("obrazek-b", "stejný obrázek jako na slidu obrazek-a")
        self.expect("obrazek-c", "stejný soubor")
        self.assertNotIn("obrazek-a", self.found)

    def test_povolit_tecku(self):
        _, found = run(os.path.join(FIX, "text"), "--povolit-tecku")
        self.assertNotIn("tecka", found)

    def test_ignoruj_obrazek(self):
        _, found = run(os.path.join(FIX, "text"), "--ignoruj-obrazek", r"foto-\d")
        self.assertNotIn("obrazek-b", found)
        self.assertNotIn("obrazek-c", found)

    def test_details(self):
        self.assertEqual(text("<p>Varianta A je klidná.</p>"), [])
        self.assertEqual(len(text("<p>Sál A posilovna.</p>")), 0)   # "sál A" is a label
        self.assertEqual(len(text("<p>Hala A posilovna.</p>")), 1)
        self.assertEqual(len(text("<p>„Česky“ a&nbsp;dobře.</p>")), 0)
        self.assertEqual(len(text("<p>“English” style</p>")), 1)
        self.assertEqual(len(text('<img alt="Dům \u2013 zahrada">')), 1)
        self.assertEqual(len(text("<p>v\n   Praze</p>")), 1)      # source newline renders as space
        self.assertEqual(len(text("<p>30&#160;% a&nbsp;5&nbsp;kWh</p>")), 0)
        self.assertEqual(len(text("<p>5 metrů, 2 a 3</p>")), 1)   # only "a 3", not "5 m"
        self.assertEqual(text("<p>A · B · C</p>", tecka=True), [])

    def test_bad_usage(self):
        r, _ = run(os.path.join(FIX, "neexistuje"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("neexistuje", r.stderr)


@unittest.skipUnless(HAS_PW, "Playwright is not installed")
class RenderChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r, cls.found = run(os.path.join(FIX, "render"), "--render", "--ignoruj-obrazek", ".")

    def expect(self, slide, word):
        got = self.found.get(slide, [])
        self.assertTrue(got and all(word in g for g in got), f"{slide}: {got}")

    def test_render(self):
        self.assertEqual(self.r.returncode, 1, self.r.stderr)
        self.assertNotIn("cisty", self.found)
        self.expect("pretek", "přetéká")
        self.expect("paticka", "patičky")
        self.expect("mimo", "mimo slide")
        self.expect("deformace", "deformovaný")
        self.expect("mrizka-obrazky", "různou výšku")
        self.expect("mrizka-nadpisy", "počet řádků")


class RenderMissing(unittest.TestCase):
    @unittest.skipIf(HAS_PW, "Playwright is installed")
    def test_skip_message(self):
        r, found = run(os.path.join(FIX, "render"), "--render", "--ignoruj-obrazek", ".")
        self.assertIn("Render kontroly přeskočeny", r.stdout)
        self.assertEqual(found, {})
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
