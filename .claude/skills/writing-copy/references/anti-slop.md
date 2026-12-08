Sources, read 2026-11-28: blader/humanizer v4.0.0 (MIT, Siqi Chen), hardikpandya/stop-slop (MIT, Hardik Pandya), Wikipedia "Signs of AI writing" by WikiProject AI Cleanup (CC BY-SA 4.0; reached through humanizer, which is built on it, the page itself was blocked in that session). Patterns paraphrased, no text copied. Czech adaptation is Kuba's practice: `[praxe]` seen repeatedly, `[hypotéza]` plausible, not checked.

# Anti-slop: catching AI-written text

Use on every draft before delivering and on any text Kuba pastes for review. Basics already live elsewhere, do not repeat them here: banned marketing words and the "nejde jen o X, ale o Y" trick (`../brand-studio/references/wording.md`), no em or en dash (repo CLAUDE.md), hype, exclamation marks, cut a third, read aloud (SKILL.md Step 6 and Gotchas), headline tricolon and "not just X" (`designing-visuals`).

Why it happens: a model picks the choice that fits the most readers and subjects. A person picks for one reader and one subject, so human choices are uneven and specific. Every tell below is the default choice showing. Word lists age with each model release; structural habits persist, so weigh structure over vocabulary.

Strength: tells marked **strong** justify an edit on one sighting. Tells marked *weak alone* need two or more other tells in the same passage before you act.

## Word and phrase tells

- **Stock AI words, EN** (tells wherever they appear, worst in clusters): delve, tapestry, testament, pivotal, crucial, key (adj.), intricate, meticulous, vibrant, robust (figurative), landscape (abstract), underscore, highlight (verb), showcase, foster, garner, bolster, enhance, align with, interplay, enduring, valuable, quietly, additionally, actually.
- **Czech equivalents** [praxe]: "klíčový", "zásadní", "stěžejní", "nedílná součást", "hraje klíčovou roli", "podtrhuje", "zdůrazňuje", "odráží", "přispívá k", "posiluje", "pestrá paleta", "široká škála", "celá řada", "jedinečný zážitek", "nezapomenutelný", "pečlivě", "bezesporu", "nepochybně".
- **Time and world openers:** "in today's fast-paced world", "in a world where". CZ: "v dnešní uspěchané době", "v dnešním digitálním světě", "ve světě, kde...", "v době, kdy..." **strong** as a first sentence.
- **Inflated significance:** marks a pivotal moment, sets the stage, lasting legacy, evolving landscape, the future looks bright. CZ: "představuje milník", "otevírá novou kapitolu", "posunout na další (novou) úroveň", "nová dimenze", "budoucnost vypadá slibně", "a to je teprve začátek". Keep the fact, drop the meaning attached to it, end on the last concrete fact.
- **Avoiding is and has:** serves as, stands as, represents, boasts, features, offers. CZ: "slouží jako", "představuje", "se pyšní", "může se pochlubit", "disponuje", "nabízí" (where "má" works). Write "je", "má".
- **Nominal style** (Czech form of the same habit) [praxe]: "provádět realizaci", "dochází ke zvýšení", "za účelem zajištění", "v rámci", "z hlediska", "s ohledem na", "s důrazem na", "s cílem". Turn the noun back into a verb: "zvýší", "aby", "pro".
- **Sales scenery:** nestled, in the heart of, breathtaking, rich heritage, must-visit. CZ: "v srdci Prahy", "ponořte se do světa", "objevte kouzlo", "spojení tradice a modernity", "s láskou k detailu", "do posledního detailu", "bez kompromisů", "vaše cesta k...". Say what the thing is and where.
- **Throat-clearing and staged candor:** here's the thing, let's dive in, let's break it down, honestly?, let's be real, the truth is, it turns out. CZ: "pojďme se podívat", "pojďme si to rozebrat", "řekněme si to na rovinu", "buďme upřímní", "upřímně?", "a tady to začíná být zajímavé", "tady je háček", "jde o to, že". **strong.** Cut the run-up, start with the point.
- **"The part" and "the thing":** the hard part is, the part that matters. CZ: "to nejtěžší je", "to podstatné je", "ta zajímavá věc je". Name the thing.
- **Editorializing:** it's important to note, it's worth mentioning, it should be emphasized. CZ: "je důležité zmínit", "stojí za zmínku", "je třeba zdůraznit", "nesmíme zapomenout". Cut; if it matters, the sentence shows it.
- **Connective padding** at sentence starts: moreover, furthermore, additionally, in addition. CZ: "navíc", "kromě toho", "dále", "rovněž", "zároveň", "v neposlední řadě". *Weak alone*; three in a paragraph is a tell.
- **Summing up:** in summary, overall, ultimately, at the end of the day. CZ: "celkově lze říci", "závěrem", "shrnuto a podtrženo", "na konci dne" (a calque), "ve výsledku". Cut the restating sentence.
- **Intensifiers and hedges:** really, truly, genuinely, simply, literally, fundamentally. CZ: "skutečně", "opravdu", "naprosto", "doslova", "zcela", "v podstatě", "jednoduše". Cut those that add no information; keep adverbs that do ("denně", "ručně").
- **Stacked qualifiers:** could potentially, might arguably. CZ: "mohlo by potenciálně", "do jisté míry by se dalo říci", "v určitých případech může". Keep one qualifier when the evidence needs it. *Weak alone.*
- **Lazy extremes:** every, always, never, everyone, nobody doing vague work. CZ: "každý", "vždy", "nikdy", "všichni", "nikdo". Replace with the real scope.
- **Calques from English** [praxe]: "dává smysl" in formal copy, "udělat rozdíl", "adresovat problém", "přinést hodnotu", "mít dopad", "být v souladu s", "zažít" (experience) everywhere, "hrát roli". Use the Czech verb.
- **Possessive and pronoun overuse** [praxe]: "váš tým, vaše data, vaše cesta"; explicit subjects Czech drops ("My jsme tým, který..."). Czech leaves both out where context carries them.
- **Vague association:** associated with, linked to. CZ: "je spojen s", "souvisí s", "v souvislosti s". Name the relation (founded, runs, supplies) or keep it vague only when you do not know it.
- **Borrowed authority:** experts say, studies show, featured in a list of outlets. CZ: "odborníci tvrdí", "studie ukazují", "podle mnoha zdrojů", "jak známo". Name the source and what it said, or cut. Ties to `standards/fakta-a-cisla.md`.
- **Chatbot residue:** great question, I hope this helps, let me know, want me to. CZ: "Skvělá otázka!", "Doufám, že vám to pomůže", "Dejte vědět", "Chceš, abych...", "Samozřejmě!". **strong.** Remove the wrapper, keep the content.
- **Knowledge-limit filler:** based on available information, not widely documented, likely grew up. CZ: "dle dostupných informací", "není veřejně známo", "pravděpodobně", "lze předpokládat". Say what the source does not show, or cut. Never fill the gap with a plausible guess.

## Structure and rhythm tells

- **Not X but Y, all forms** **strong:** "není to jen X, je to Y", "nejde o X, jde o Y", "nejen X, ale i Y", "X spíš než Y", the split form "To neznamená X. Znamená to Y.", the clipped tail ("..., žádné hádání"). Allowed when there is a real reason: the reader really believes the negative half, or both halves carry information. Judge each one, do not strike it blindly (Kuba, 8. 12. 2026).
- **Question reframe** **strong:** "otázka není jestli, ale kdy", "skutečná otázka zní", "problém není X, problém je Y", "odpověď není X". State Y.
- **Negative listing:** "Není to X. Není to Y. Je to Z." State Z.
- **Fake transformation:** "přestává být X a stává se Y", "z X se stává Y". Say what changed and who changed it.
- **One-line closers** **strong:** a one-sentence paragraph that restates the last one; "A to je ta pravá výhra.", "Na tom záleží.", "Přečtěte si to znovu.", "Nechte to chvíli působit.", "A to je v pořádku." The same closer after every section is the tell at page scale.
- **Explaining the example:** after a story or number, a sentence that names what it showed ("To ukazuje, jak důležitá je...", "Poselství bylo jasné:"). Cut unless it adds a consequence the example did not show.
- **Dramatic fragments:** "Žádné kompromisy. Žádné výmluvy. Jen výsledky.", "Rychlost. Kvalita. Cena.", "každý. jeden. den.", a word in CAPS for stress. Short punchy lines are wanted (Kuba, 8. 12. 2026); the tell is the stock recipe, not the length. Keep a short line when it carries a concrete fact or an image only this text has; merge the generic ones (abstract nouns, triads of adjectives, word-per-line rhythm) into one sentence with a specific claim.
- **Forced triads:** three adjectives, three examples, three parallel sentences then a lesson ("rychle, jednoduše a efektivně"). Check that each item is a distinct idea; two beat three; keep three only when there are three.
- **Sayings that sound deep:** "X je jazykem důvěry", "X je měnou Y", "X není nástroj, ale zrcadlo", "v jádru", "ve své podstatě", "o to tu jde především". Replace with the plain claim. If it sounds like a pull quote, rewrite it.
- **Arguing with no one:** "Nechci tím říct, že...", "Nebudu tvrdit, že...", "Aby bylo jasno", "Svádí to k tomu...", "Mohlo by se zdát, že... ale". Cut objections nobody raised; keep one the reader would really weigh.
- **Cleft openers** [praxe]: "To, co nás odlišuje, je...", "Co dělá X výjimečným, je...", "Proč na tom záleží? Protože...". Lead with the subject: "Pečeme v noci."
- **Rhetorical question answered at once:** "Výsledek? ...", "Proč? Protože...", "Zní to složitě? Není.", "Co kdybych vám řekl, že...". Keep a question only when the reader would really ask it and the answer surprises.
- **"Whether you're X or Y":** CZ "Ať už jste začínající podnikatel, nebo velká firma". Write for one reader.
- **False ranges:** "od snídaně po večírek", "od startupů po korporace", "od A až po Z" where the two ends are not a real scale. Name what is actually covered.
- **Synonym cycling:** značka, firma, společnost, brand for one thing in one paragraph (Czech school teaches it, so models overdo it) [praxe]. Pick one name and repeat it.
- **False agency:** "data nám říkají", "trh odmění", "rozhodnutí vzniklo", "stížnost se stala opravou". Name the person who acts. Deliberate personification in a campaign line is a choice, not a tell.
- **Narrator from a distance:** "Lidé mají tendenci...", "Tohle se děje, protože...", "Nikdo to tak nenavrhl." Put the reader in the scene with "ty" or "vy".
- **Passive hiding the actor:** "bylo rozhodnuto", "je realizováno", "bylo dosaženo". Name who. Czech reflexive passive in neutral info ("otevírá se v 9") is fine. *Weak alone.*
- **Metronome rhythm:** three sentences in a row of the same length, same opening word or same shape; every paragraph ending on a punchy line. Break one, vary endings.
- **Re-explaining in a reply:** a mail or message that restates the problem and the diagnosis before the decision, which sits in the last line. Lead with the decision, keep only the one fact the reader lacks.
- **Writing about the text:** "níže najdete", "v této sekci se podíváme", "jak uvidíme dále", "tento text vznikl na základě". Cut; let the text move.

## Formatting tells

- **Bold labels on every list item** ("**Kvalita:** kvalita byla zlepšena..."). If labels carry nothing, turn the list into a sentence. Bold only what a skimming reader must not miss, at most once per screen.
- **Decorative headings:** emoji or arrows in headings and bullets, a rule between every section, a heading written for effect ("Rozhodnutí na jedné obrazovce") instead of what the section holds, a first sentence that repeats the heading ("## Rychlost / Na rychlosti záleží.").
- **Lists for everything:** bullets or a table where two sentences would do; the same three-bullet block under every heading.
- **Wrong quotes for Czech:** straight "..." or English curly quotes in Czech copy. Czech uses „...“. (In English text the tell is the reverse: curly quotes where the format uses straight ones, *weak alone*.)
- **Czech typography ignored** [praxe]: a one-letter preposition or conjunction ("v", "k", "s", "z", "o", "u", "a", "i") left at the end of a line, no space before units, "%" glued to the number in body copy, title case in headings. Use a non-breaking space after one-letter words.
- **Leftovers:** markdown (`**`, `#`) in a plain-text mail or CMS field, "Předmět:" inside a post, unfilled placeholders ("[Název firmy]", "XY" without a note), citation debris (`oaicite`, `turn0search`, `utm_source=chatgpt.com`), an abrupt change of register mid-text. **strong.**
- **Ty and Vy drifting**, or a capitalised "Vy" in mass copy where the brand writes "vy" [praxe]. One form per channel, as set in the brand context.

## Rhetorical tells

- **Clever, empty, unconnected:** lines that sound wise but do not link to the sentence before or after ("Protože na detailech záleží.", "Design je víc než estetika."). Test: what does it claim, and can it be false? If neither, cut or replace with the fact behind it.
- **Vague declaratives:** "Důvody jsou strukturální.", "Sázky jsou vysoké.", "Důsledky jsou reálné." Name the reason, the stake, the consequence.
- **Telling instead of showing:** "Tohle je opravdu těžké.", "Takhle vypadá skutečné vedení." Show the hard thing or the act.
- **Manufactured permission and intimacy:** "A to je v pořádku.", "Slibuju.", "Věřte mi.", "Přemýšlejte o tom." Cut.
- **Reassurance as hedge:** "Ne vždy. Ne dokonale. Ale...". State the real limit once.
- **Generic warmth:** "jsme tu pro vás", "záleží nám na vás", "s vášní pro...". Replace with the act that proves it (opening hours, who answers the phone, a guarantee).

## Repair procedure (rewrite, do not just delete)

Deleting tells leaves thin, polite text. Each removal needs a replacement that carries more.

1. **Mark first, edit second.** Read the whole text once and mark every tell, strong first; check paragraph shape as well as sentences (a contrast split over two sentences, the same closer under every section).
2. **Find the claim.** For each marked sentence ask what it says that the reader did not know. If nothing, cut it. If something, write that something plainly.
3. **Make it specific.** Swap the abstract noun for the concrete one: "kvalitní suroviny" becomes the flour, the mill, the hour. Numbers, names, places, times, materials, process steps. Missing a fact you need: ask or write a simpler true sentence; never invent one, use [verify].
4. **Competitor test on every line.** Could the nearest competitor sign this sentence unchanged? Then it is filler. Rewrite toward what only this brand does or has.
5. **Verbs over nouns, actors over passives.** "Dochází ke snížení nákladů" becomes "Ušetříte třetinu za dopravu" (if true). Use "je" and "má".
6. **Vary sentence length on purpose.** Mix a long sentence that carries a reason with a short one that lands a fact. No three in a row of one shape.
7. **Keep the voice.** If Kuba or the client gave a sample, match its sentence length, word choice, punctuation and openings; the sample overrides this list. Keep what carries a person: an odd specific detail, mixed feelings, a real aside in parentheses, a self-correction, the writer's anger or humour at full strength. Informal text with no tells stays as it is.
8. **Check nothing was lost.** Compare with the original: every fact, name, number, date, claim and ranking still there and unchanged. Cutting triads, hedges and bold labels drops facts most often.
9. **Rewrite the paragraph, not the phrase.** If a sentence stays awkward after patching, rewrite the paragraph around its main point.

## When not to act

A person can use any of these on purpose. Leave them inside quotes, titles, names, and text that discusses the phrase. Text from before late 2022 is not AI. Judging by feel is close to chance, so act on weak tells only in clusters. A deliberate rhetorical device in a campaign line (a real contrast, a planned triad, a personified product) is a craft call: keep it and say why in one line.

## Page-level scan (Blažek checklist, tested on Kuba's texts 7. 12. 2026)


- Run it on approach, values and vision passages and on column headings first, not evenly over the whole text.
- **"Not X but Y" at most once per page, and only with a reason** (the reader holds the negative half, or both halves inform). Rewrite the others as a positive claim with an example.
- **A section or column heading says what is under it, not a slogan.** Three slogans side by side, or caps in the middle of a word ("SPOLUpráce"), read as AI.
- **The same footer line or quote on every page is filler** (sign 5 at page scale).
- **After every round with a second model or a critic,** re-check signs 8 and 12 in the sentences that model contributed.
- Do not count quotes, the genre (a refrain in a children's story), Kuba's deadpan fragment that carries a fact, or functional labels.

## Final check (run before delivering)

1. Any first sentence about "dnešní doba", "svět" or a run-up ("pojďme")? Start with the point.
2. Any "není to X, je to Y", "nejen... ale i", "otázka není jestli"? Keep it only with a real reason; otherwise state Y.
3. Any one-line closer, generic fragment row or rhetorical question answered at once? Merge or cut; keep short lines that carry a fact.
4. Any triad? Is each item distinct, or would two do?
5. Stock words: "klíčový", "zásadní", "jedinečný", "posunout na další úroveň", "nedílná součást"? Replace with the fact.
6. Nominal chains ("v rámci", "za účelem", "dochází k")? Turn into verbs.
7. Three sentences of one length or one opening in a row? Break one.
8. Page level: more than one "not X but Y" on a page, slogan headings, the same footer on every page?
9. Bold labels, emoji, arrows, English quotes, one-letter prepositions at line ends, leftover markdown or placeholders?
10. Could a competitor sign each line? Is there at least one detail only this brand has?
11. Facts, numbers and names unchanged against the source? Every number sourced or [verify]?
12. Score 1 to 10: directness (statements, not announcements), rhythm (varied, not metronomic), trust (respects the reader), authenticity (sounds like a person), density (nothing cuttable). Under 35 of 50: revise before showing.
