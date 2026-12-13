---
tema: Průběh zakázky: podklady, rozsah, potvrzovací brána, paměť, hodiny
zdroj: Vault inbox (FVE klient 16. 10. až 20. 11., Branding 12. 11. 2026)
jistota: vysoká až střední
aktualizovano: 2026-11-24
---

# Práce na zakázce

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Laťka pro každý výstup: `standards/kvalita-prace.md` (pochop cíl, odevzdej hotové, zkontroluj sám, rozhoduj řemeslo, z komentáře oprav příčinu).

## Na startu
- **Checklist podkladů** jako jeden živý dokument: co potřebujeme od každého klienta (fotky a parametry, rozměry, data, smlouvy), co dodáme my, co je specifické pro tuhle zakázku. Na konci hotový text pro rozhodovací orgán klienta. Otázky na obhlídku zvlášť. (střední)
- **Blokery dřív než výstup** (`standards/spoluprace-s-kubou.md`, bod 8).

## Rozsah
- Každý nový úkol porovnej s rozpadem práce a nahlas řekni, jestli sedí, nebo je "mimo balíček". V backlogu u úkolu poznámka, jestli je v původním rozpadu. Hodiny stavby nástrojů (skilly) logovat zvlášť od kreativní práce. (Díky včasnému pojmenování šel klientovi návrh rozšíření.)

## Potvrzovací brána
- Fáze 1: interaktivní artefakt (plán s editorem), ve kterém člověk zvolí, co rozhoduje on, ručně upraví a potvrdí. Potvrzení se ukládá do databáze artefaktu (declare_capabilities s db, čtení db_get). Řádek "ručně upraveno" a fotky zdrojů u každého objektu.
- Fáze 2: teprve z potvrzených dat vznikají ostatní výstupy.
- Po pozdní změně: přepočítat a upravit na místě (`standards/fakta-a-cisla.md`).

## Paměť zakázky
V repu klienta (`templates/client-repo/`) to pokrývá: rozhodnutí v `docs/decisions/` (s důvodem: který prvek fungoval), `brand-context.md` jako živý zdroj pravdy (staré pravidlo se smaže, když ho nahradí nové), `open-questions.md`, `LINKS.md`. K tomu:
- **`LOG.md`** (skill `running-projects`): nahoře „Stav teď“ (co platí, hotové, rozpracované, kde leží data, co nedělat), pod tím datované záznamy: kontext, Kubova slova, rozhodnutí, proč, zamítnuté, co je otevřené, technické pasti. Psát po každém rozhodnutí, ať jde navázat v nové session. (vysoká)
- **Backlog**: úkoly, které ještě neběží, s poznámkou o rozsahu.
- **Time log**: tabulka datum, výstup, hodiny, stav (odhad / potvrzeno), poznámka. Na konci session Claude navrhne řádek, Kuba potvrdí. Hodiny = Kubův čas, ne délka chatu. (vysoká, běží od 5. 11.)

## Druhý názor
- Když dokument vznikal nad cizí studií, nech připravit prompt jen se zadáním a vlastními daty a pusť ho v nové session. Ukáže, co je ukotvené cizím podkladem. (nízká, přínos neověřen)
- Oponentura cizí studie: `workflows/oponentura-studie.md`.
