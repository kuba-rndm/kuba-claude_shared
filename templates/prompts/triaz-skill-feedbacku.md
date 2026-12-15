---
tema: Triáž skill feedbacku v konverzaci, kde skill vznikl
zdroj: Vault inbox, sběr 24. 11. 2026
jistota: vysoká
aktualizovano: 2026-12-15
---

# Triáž skill feedbacku v konverzaci, kde skill vznikl

Branding, 5. 11. 2026, po čtyřech testech FVE skillu. Kuba iterativně dotáhl. Vysoká priorita se opravuje hned, Střední a Nízká po OK.

Kdy použít: po sérii testů skillu, posílá se do konverzace, kde se skill stavěl, s odkazem na dokument se zjištěními. Klíčové: v1 výstupy jsou hlavní podklad, upravené verze ukazují, co skill neumí; Vysoká priorita se opravuje rovnou, Střední a Nízká až po OK. Schváleno Kubou (iterativně dotahoval, použito).

```
Ahoj, máme za sebou [počet] testů skillu [název skillu]. Zjištění jsou v dokumentu Skills feedback: [odkaz]

Primární podklad jsou výstupy. U každého testu máš dvě verze:
- v1 = čistý výstup skillu, podle toho hodnoť skill,
- upravená = kam jsem to pak dotáhl ručně, rozdíl mezi nimi ukazuje, co skill neumí.

[test 1: krátký popis] v1: [odkaz] · upravená: [odkaz]
[test 2 ...]

Sekundární podklady (konverzace, vizuály, plánky) otevírej, jen když bez nich nějaký bod nepochopíš. Když se k něčemu nedostaneš, řekni to a jeď dál.

Hlavní problém je [kde je nejvíc chyb, např. ilustrace, ne texty]. Podle toho rozděl pozornost.

Co od tebe chci:
1. Načti Skills feedback celý (přes Docs nástroje, ne odhadem) a projdi v1 výstupy. Porovnej v1 s upravenými verzemi.
2. Triáž do jedné tabulky: sluč duplicity napříč sekcemi; ke každému bodu soubor ve skillu, kterého se týká (SKILL.md, references/*.md, skript, šablona); typ: chyba v kódu / chybějící pravidlo / nová funkce; [hlavní problém] na začátek.
3. Rovnou oprav všechno s prioritou Vysoká.
4. U Střední a Nízké mi dej návrh a pořadí, implementuj až po mém OK.
5. Přidej nezávislé review subagenty, kteří výstup zkontrolují, než ho skill odevzdá. Persony navrhni sám podle oboru (odborník, laik zákazník, komunikace).
6. Zapracované řádky v dokumentu přesuň do sekce Hotovo s datem a verzí skillu. Nové problémy připiš jako Nové.
7. Na konci krátce: co se změnilo, která pravidla přibyla, co přetestovat. Jako regresní sadu ber tyhle testy.

Nepoužívej em dash.
```
