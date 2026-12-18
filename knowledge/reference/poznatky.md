---
tema: Obecné poznatky z knihovny referencí, vzorce, které se opakují napříč záložkami
zdroj: "položky v této složce (X, IG, Threads, YouTube, 23. 10. až 7. 12. 2026) a starší výpisky v ../vypisky/"
jistota: střední u vzorců s 3 a více nezávislými zdroji, jinak nízká (označeno)
aktualizovano: 2026-12-17
---

# Poznatky z referencí

Vzorec se sem dostane, až ho potvrdí víc nezávislých položek. U každého: co platí, odkud, kde už to u nás je, co z toho plyne. Když vzorec dozraje do pravidla, přesune se do skillu nebo standardu a tady zůstane odkaz.


2. **Hodnota za komentářem je marketingový trychtýř, ne zdroj.** „Napiš SKILL / INSPO / HOME a pošlu ti to“: Blažek, design4me (2×), Cooper Simson, Kotryna Bass, Hairline, storytelling playlist, Kitchen Hacks, AI product photography guide; Emm (Scenario) dokonce popisuje, že po komentářích dostal jen landing page. Čísla: Blažek 523 lajků a 1 148 komentářů, design4me 12,7 tis. lajků a 1 877 komentářů. **Jistota: střední** (vzorec jasný, dosah neměřený). **Plyne:** (a) Strýček za Kubu nekomentuje, obsah hledá jinde nebo píše „za bránou“; (b) pro Kubův vlastní obsah je to doložený mechanismus dosahu, ale stojí důvěru; rozhodnutí je jeho (návrh, ne pravidlo).

3. **Značka se předává dvakrát: pro lidi a pro AI.** Baked („DESIGN.md, BRAND.md a Claude skill, no more figma deliverables“), AmirMušić (brandbook jako paměť agenta a plánované rešerše obsahu), Riyvir (předávka jako živý systém), Elaya (vkus v jedné sekci skillu). **Jistota: střední.** U nás: `../branding/brand-soubory-pro-ai.md`, `../branding/design-md-principy.md`. **Plyne:** do nabídky jako standardní výstup identity, ne příplatek; věta „píšu manuál dvakrát“ je srozumitelná klientovi.

4. **Agent má svůj výstup vidět, ne jen napsat.** Stageshow (agent natočí animaci a opraví, co najde), Scenario Kinetic Film (kontrola každého snímku), Lydia Hallie („definuj hotovo, ověřuj“). **Jistota: střední.** U nás: `standards/kvalita-prace.md` bod 3 (otevři render). **Plyne:** u motion a webu screenshot nebo záznam jako povinný krok smyčky, ne volitelný.

5. **Mikronástroj na jednu zakázku je normální krok explorace.** Hewar (vlastní „engine“: posuvníky na typo, texturu, motion), Julián Leiss (stopa iterací), Kush Bothra (Experiments: loader, komponenta). **Jistota: nízká až střední.** **Plyne:** když Kuba chce vidět hodně variant jedné věci, postavit ovládací panel místo 20 statických verzí; nástroj nedokonalovat, většina se použije jednou.


7. **AI účty jsou z velké části šum; designéři jsou signál.** Threads: asi 1 ze 6 uložených má obsah; IG AI účty převážně „comment X“; nejvíc přinesly posty konkrétních praktiků (Baked, Stageshow, Hewar, Kelman, Riyvir). **Jistota: střední.** **Plyne:** Strýček jde do hloubky u praktiků a jejich profilů, AI zpravodajské účty jen počítá.

8. **Kontrast „X, ne Y“ roste s počtem kol přes modely.** Test Blažkova listu na Kubových textech: maily čisté, nejvíc znaků na straně, kterou přepisovaly dva modely. **Jistota: nízká** (jeden test). U nás: `../remeslo/ai-znaky-v-prispevcich.md`. **Plyne:** po každém kole s Gemini nebo kritikem projet znaky 8 a 12 zvlášť.

9. **Reference do čísel, pak kritik proti referenci.** Tři z pěti přečtených videí (Jack Roberts 2x, Grace Leung) staví na tomtéž: dát hotovou referenci místo popisu, nechat ji rozebrat na měřitelná pravidla (letter spacing, radius, stíny, poměry), z pravidel postavit znovu a pustit kritiky s oddělenými otázkami (brief, kvalita, věrnost). Bezohledný srovnávací audit „můj web vs. reference“ do HTML je nejlevnější první pokus. U nás: `workflows/smycka-na-projektu.md`, `../branding/brand-soubory-pro-ai.md`; detail a prompt v [claude-design-videa.md](claude-design-videa.md). **Jistota: nízká až střední** (praxe autorů, žádné měření).

10. **Portfolio vlákna na X jsou produktoví designéři a vývojáři, brand skoro chybí.** Z top 20 odpovědí pod „Drop your portfolio URL“ ani jeden web identity designéra (8. 12. 2026). Nejlépe sdělují ti, kdo dají ke každé případovce jednu větu s výsledkem, ideálně v čísle (aminatolatunji, jeissonabc, mimosa); „web jako předmět“ (Windows, 3D pokoj, stůl) se pamatuje, ale schovává práci. Pro Kubovo portfolio: věta s výsledkem u každé práce, práce hned nad ohybem. Detail: [portfolia-a-profily.md](portfolia-a-profily.md). **Jistota: nízká** (jedno vlákno).

**Doplnění 10. 12. 2026, mikronástroje:** další dva nezávislé hlasy: [Pixel Point](https://www.youtube.com/watch?v=E4KV58Uz4Qw) a [maxvoltar](https://www.threads.com/@maxvoltar/post/Dgqa7T9PwRu); podrobnosti ve výpisku.

11. **Méně instrukcí, víc ověření hotového.** Tři nezávislé zdroje za dva týdny: Anthropic Unhobbling (zesilovače a rituály kontroly zdražují, viz výpisek 10. 12.), gabriel1 „master prompt“ (každé tvrdé pravidlo ubírá, škrtat 2 až 4krát, dokázat, že to funguje) a odpovědi u toankhontech (nejvíc pomohlo „ověř, než řekneš hotovo“, jeden úkol a čerstvý agent, zákazy do hooků). U nás už platí (`CLAUDE.md`, Autonomy 2 a 6); co zbývá: pravidelný úklid pravidel a tvrdé zákazy přesouvat do hooků. Detail: ../vypisky/zalozky-2026-12-17.md. **Jistota: nízká až střední** (praxe, jediné čísla z benchmarku Anthropicu).
