# Pipeline: tools, source, images, render, export

How a deck gets made and shipped, from real decks (kavárna (klient), NDA klient, klient z FVE, December 2026).
Read with SKILL.md steps 1 (tool), 3 (build), 5 (check) and 6 (export).

Contents
1. Choosing the tool
2. Source of truth
3. Assets
4. Images module
5. Rendering and checks
6. Export
7. Known gotchas

## 1. Choosing the tool

| Situation | Tool | Note |
|---|---|---|
| Default, Claude builds and Kuba comments | Claude Slides artifact | comments in threads, Present mode, export from Share |
| Client edits the deck himself, or Kuba says so | Google Slides | Carlito instead of Lato, Czech language set on text |
| Brand manual, design source, blocks Kuba retouches | Figma | `workflows/figma-manual.md`; export blocks into the deck |
| Print or a fixed file for mail (mini deck, offer A4) | HTML to PDF via headless Chromium | `@page` size in mm, fonts embedded from local TTF |
| Client asks for PowerPoint | PPTX export from Slides | check it opened in PowerPoint, embeds are flattened |

A deck can combine them: Figma as design source, Slides as the presented deck, PDF as the mailed copy.

## 2. Source of truth

- **Read the Slides type's own instructions before building** (claude-artifacts: `list_types` query
  "slides", then `describe_type`, plus the type's reference/format.md and `images.md`). They
  define the files: `project/deck.json` (`v:5`, `format`, `order`, `sections`, `faces`),
  `project/deck.css` (shared rules, sent with the index before any slide) and
  `project/slides/<id>.html` (exactly one `<section id>`, notes in one last `<aside>`).
- **The deck source lives in git in the project**, the artifact is the published copy. Two proven
  forms:
  - a mirror of the artifact files: `deck.json`, `deck.css`, `slides/<id>.html`
    (klient z FVE `vystupy/prezentace/<deck>/`, NDA klient interior variants);
  - a generator script that writes them (NDA klient `build_deck.py ROOT` writes `project/...`).
  kavárna (klient) had the slides only in the artifact: every fix meant reading files back first and no
  diff history. Do not repeat that.
- **Write files with the file tool, one per slide** (the type's instructions say so for revisions).
  A generator script is fine for the git source: it writes to a scratch root, then publish those files.
- **Publishing:** first build `create_from_type` once, then `publish_files` with `mode "patch"`,
  `deck.json` + `deck.css` + cover first, then three slides per call. A small change to one slide:
  `edit_version` with `path`. Every call needs `base_version` from the last result; a conflict means
  someone (often Kuba in the editor) saved meanwhile: list and read again, keep his edits.
- **Generator with Kuba's live edits** (designové studio deck B, second occurrence after kavárna): before any
  build pull the live slides and `deck.json` (`read_file`) into `overrides/`; slide order comes from
  the live `deck.json`, never a hardcoded list; fields Kuba edits (claim, pill, screen choice) are
  read from the live file; hash each slide against live and publish only the changed ones.
- **Log the version id after every publish** in the project LOG (`deck 1797261376-db89: what
  changed`). Before work, compare with the live version (`get_artifact` or `list_files`): the LOG
  lagged the live deck in kavárna (klient).
- **Hidden slides:** `<section id hidden>` stays in the deck but is skipped (klient z FVE variant slides
  `var1` to `var3`). Rejected slides go hidden behind the Archiv slide, never deleted.

## 3. Assets

- Every image is uploaded (`upload_asset`) and referenced as `/_blob/<id>` verbatim. Never a URL,
  local path or `data:` URI in a slide.
- Keep a map `obrazky.json` `{"<blob id>": "/abs/path/local.png"}` next to the source, or store the
  local copies named by blob id (klient z FVE `obrazky/<id>.svg|png`). It feeds
  `nahled.py --obrazky` and lets a later session rebuild or swap an image.
- Size before upload: about 2× the box it fills (a full bleed slide: 3840 px wide is plenty).
- Keep the **true ratio**: note width × height per file; the `<img>` box takes that ratio, or
  `object-fit:cover` with a crop you chose on purpose. Diagrams and drawings `contain`.
- **Screenshots of an app or web page (Kuba, 16. 12. 2026):** either the whole screen or a strip, always
  from the top and at full width, cropped only at the bottom; never cut the sides, the header or the logo.
  To show a detail, take a new screenshot of just those blocks (element screenshot), not a crop of the
  full screen; one readable column or block beats a whole unreadable screen. Box: `object-fit:contain`,
  `object-position:top`, box ratio equal to the image. Grab with Playwright and
  `--use-mock-keychain` (or `scripts/headless.sh`), never a browser that asks for the keychain.
- **Web pages on a slide** (designové studio deck B): a section with content, never the hero with its
  headline; a dark page goes on a white slide as a card with a shadow; the page's intro sentence as
  real text with its steps plus one or two best screens, no duplicate screen, no empty price block.
- **Sharp screenshots of a canvas or deck:** the built-in pane gives about 800 px; a private
  artifact's URL serves only a login shell to headless. Proven path: pull the files (`read_file`,
  blobs via `read_asset`), rewrite `/_blob/` to local files, render with `scripts/headless.sh` at
  1440 wide with `--force-device-scale-factor=2 --force-prefers-reduced-motion`, crop with PIL.
- Uploaded SVG loses `<style>`, animation and embedded images: style by attributes or export PNG.
  `<text>` in SVG renders in a system font: labels go as `<p>` over the image.
- Local image source of the project: one folder (`prezentace/img/` in kavárna (klient)), named by slide
  and variant (`ai6-bar-c-ilustrace.jpg`).

## 4. Images module

Pick the route by what the image must be true to. Every AI image is an illustration, never proof:
the client's real object is drawn or composited from their own material.

| Need | Route | Fallback |
|---|---|---|
| Mood, concept, scene that does not exist yet | Figma AI (gpt-image) in the project Figma, then export | skill `nano-banana` with `nano-banana-prompting`; Gemini 429 or quota out: Figma AI, or a composite |
| New element in the client's real space (screens, signage, graphics) | local compositing script into the client's own render or photo (kavárna `bar_kolmo.py`: perspective from a vanishing point, element drawn with PIL) | Figma block over the photo, labelled as a sketch |
| Material or colour variants of an architect's render | recolor by mask (NDA klient `recolor.py`: HSV masks per surface, colour change that keeps the light, `variants.json`) | one hand retouched variant, the rest described |
| Map, plan, diagram | own drawing script (kavárna `mapa_*.py`, skill `drawing-isometric-illustrations`, klient z FVE illustration set) | SVG by hand; never a map screenshot |
| Packaging and print mockups | Figma AI photo of the blank object + vector print on top | flat vector mockup |
| Layout and taste of any image set | skill `designing-visuals` | |

Rules:
- Read any text inside an AI image at full size; regenerate on any wrong letter (kavárna: two images
  regenerated for bad captions). Never invented text, names or numbers in an image; a placeholder
  name is marked as such.
- Save the script and the Figma node id with the output (LOG line), so a variant can be redone.
- Figma AI costs credits, Gemini has quota: batch generations, say in one line what was spent.

## 5. Rendering and checks

- **Contact sheet of every slide:** `python3 ../building-offer-decks/scripts/nahled.py slides_dir
  out_dir --obrazky obrazky.json --css deck.css [--hodnota 'REGEX=VALUE']`. It reads the order from
  `deck.json` next to the slides folder, writes `<slide>.png` and `prehled.png`, and prints KONTROLA
  lines (unfilled slot, wrong number, XY, local path) that block publishing.
- **Slide checks:** `python3 scripts/kontrola-slidu.py <slides_dir>` (this skill) for the hygiene
  list in SKILL.md step 4.
- **Blank images in a local render:** a `/_blob/` src has nothing to load offline. Pass
  `--obrazky` (map from section 3); without it, judge layout only and check images in the viewer.
- Single slide quick shot: headless Chromium screenshot at 1920 × 1080 (NDA klient `shot.sh`).
- **Then the real viewer:** open the deck on claude.ai for slides with hand placed text, grids,
  animation; the local render is an approximation (fonts, Slides drops some CSS, see section 7).
  Animation: the editor and stills show the end state; play Present once or say it was not checked.

## 6. Export

- **PDF:** from Slides (Share, Export) or HTML print. Check: fonts embedded (open in Preview, list
  fonts or look for a fallback face), links clickable (inline `<a href="https://...">` only), hidden
  slides out, notes not printed, size for mail (kavárna deck, 41 slides, was 6.3 MB; if the mail limit
  bites, shrink images or send a link). Print HTML: `@page {size: 297mm 167mm; margin:0}`,
  `print-color-adjust:exact`, local `@font-face` TTF, Chromium `--print-to-pdf
  --no-pdf-header-footer`, then a page count and a low dpi contact sheet with PyMuPDF.
- **PPTX:** export from Slides; embeds and SVG are flattened to images, `foreignObject` SVG is
  skipped. Open it once and look at fonts and line breaks before it goes.
- Export downloads were done by Kuba so far; if Claude cannot trigger the export, give him the exact
  click and the checklist above.
- **Clean copy:** notes are readable by anyone with the link, so the outgoing copy has no internal
  notes, no Archiv, no "pracovní verze" once the open list is empty.
- **Sharing check** before any link leaves: who can open the artifact, and that linked outputs
  (questionnaire, doc, Drive folder) open for the recipient. For linked artifacts read the mode with
  `get_artifact` and list the private ones for Kuba (Claude cannot change sharing). Nothing goes out without Kuba's yes.
- A questionnaire or doc built from the deck reuses the deck images (same files), and the deck
  links to it from the handover slide.

## 7. Known gotchas

- SVG `scale` transform and scaling `animateTransform` are dropped by Slides; motion goes to CSS
  `@keyframes` on `transform` in `deck.css` (kavárna (klient) LOG, 14. 12.; type `format.md`).
- Links on block elements are lost; only inline `<a href="https://...">` survives (NDA klient
  `build_deck.py` round 10b; type `format.md`).
- A local headless render shows `/_blob` images blank (kavárna (klient) LOG, 15. 12.): use `--obrazky`.
- Grid gaps or tiles running off the canvas show only at full size: render after any grid change
  (kavárna (klient) `smery`, `gap:0` fix).
- Gemini image API returned 429 or quota out mid job (kavárna (klient), NDA klient): have the Figma AI or
  compositing route ready.
- Version ids in the LOG lag the live deck when Kuba edits in the editor (kavárna (klient) LOG, 15. 12.):
  read the live one first.
- No git copy of the slides (kavárna (klient)): mirror the files into the project from the first publish.
- More than 24 pinned children in one `<div>` makes the slide vanish and read-only (type
  `format.md`).
- `<text>` inside SVG renders in a system font and clips (type `images.md`).
- Speaker notes are public with the link (SKILL.md step 4; type SKILL.md).
- Fonts from the web fall back offline in the preview; judge layout, not the face
  (`building-offer-decks`).
