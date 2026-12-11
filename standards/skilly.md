---
tema: Jak stavět, testovat, balit a udržovat skilly
zdroj: Vault inbox (FVE klient 5., 6. a 20. 11., Branding 5. 11. 2026), skill making-skills
jistota: vysoká až střední
aktualizovano: 2026-11-24
---

# Standard: skilly

Stavět přes skill `making-skills`. Tohle jsou pravidla, která přidala praxe.

## Architektura (vzor z klientského skillu na nabídky)
- SKILL.md jako kontrolní seznam kroků, `references/` po tématech s tabulkou "na co → který soubor", skripty na výpočet, render a kontrolu, šablony se sloty.
- Krok 1 vypíše, jaké vstupy přišly, co chybí a co to dělá s přesností.
- Potvrzovací brána před výstupy (`workflows/prace-na-zakazce.md`). Poslední krok kontrola: čísla proti datům, seznam XY, otevřít každý výstup, nezávislá kontrola agenty (`workflows/kontrola-agenty.md`).
- Design systém do nových artefaktů kopírovat jako `tokens.json`, ne přepisem.
- Klientský skill patří klientovi. Do tohohle repa jen vzor.

## Rozvoj
- Fungovat z minima vstupů a s každým dalším podkladem se zpřesnit. Nové schopnosti jako modul spouštěný typem vstupu, ne přepis kolem jedné zakázky. Ladit na zhruba pěti reálných zakázkách. (Slepé testy ze samotných screenshotů našly chyby, které by plná data schovala.)
- Balíček pravidelně měřit (slova, řádky), ať nenabobtná.
- Obecný skill z pilotu: `templates/prompts/skill-z-pilotu.md`.

## Šablony a skripty
- V šablonách jen sloty `{{SLOT}}`, žádné hodnoty z minulého případu. Před publikací lint: nevyplněné sloty a hodnoty, které nesedí s potvrzenými daty, blokují publikaci.
- Skript volat celou cestou, jeden obyčejný příkaz na volání, nikdy `cd` do složky skillu ani zápis do ní. Soubory zakázky v pracovní složce. `pip install` jen když skript hlásí chybějící knihovnu.
- Ilustrace generovat ze skriptu a ukládat zdroj (scéna, parametry), ne jen obrázek: obrázky z artefaktů nejdou přenést.

## Testování
- Před ruční úpravou výstupu skillu ulož surovou verzi jako samostatný artefakt (v1). Odkaz na artefakt vede vždy na nejnovější verzi, rozdíl v1 a upravené verze je nejlepší důkaz, co skill neumí.
- Skills feedback dokument: každý test = sekce s tabulkou (problém nebo návrh, priorita, stav), sekce Hotovo s datem a verzí. Spouštěč "hoď to do skills feedback". Po sérii testů triáž (`templates/prompts/triaz-skill-feedbacku.md`), testovací objekty se stávají regresní sadou.
- [nápad, neotestováno] Review subagenti na konci skillu s personami podle oboru (odborník, laik zákazník, designér, marketér).

## Balení a nahrávání (stav 11/2026, jistota střední)
- Okno pro novou verzi bere `.skill` nebo samotný SKILL.md, zip ne. `.skill` je zip s jinou příponou.
- Karta návrhu skillu umí jen SKILL.md, změněný skript se dodá jako soubor nebo celý `.skill`.
- Master je tohle repo (`.claude/skills/`). Na claude.ai se skilly od 30. 11. 2026 nenahrávají (Kuba přechází na Claude Code); klientské skilly (klient z FVE `strecha-fve`) se načítají z klientského repa připojeného k session.
