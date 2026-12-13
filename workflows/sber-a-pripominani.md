---
tema: Sběr, katalog a připomínání: logy a úkoly, ze kterých se dá dohledat cokoli, spočítat čas a nezapomenout na schůzku
zdroj: Kubův systém v praxi od 11/2026 (log dne, LOG.md projektů, jeden seznam úkolů, večerní správce, časované připomínky, návrhy hodin z logu); sepsáno jako obecný návod 9. 12. 2026
jistota: střední (postup používaný denně; výpočty a formáty ověřené na vlastním logu, u jiných nástrojů než git a Claude Docs neověřeno)
aktualizovano: 2026-12-09
---

# Sběr, katalog a připomínání

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Claude si z rozhovoru do rozhovoru nic nepamatuje. Paměť musí mít místo, kam se píše: **log** (co se stalo) a **úkoly** (co se má stát). Všechno ostatní, připomínky, časy, schůzky, dohledávání, stojí na těch dvou.

Nemusí to být git. Stačí jeden nativní dokument (Claude Docs, Google Doc, Notion, Apple Notes), do kterého Claude umí psát. Git přidá historii a vyhledávání, dokument je jednodušší na start.

## 1. Co se sbírá a kam
| Věc | Kam | Příklad zápisu |
|---|---|---|
| Rozhodnutí, vyřešená věc | log dne (+ deník projektu) | `14:10 až 15:00 · #web · ⏱ ~0,5 h · vybrán font Inter, Söhne zamítnuto (licence) → LOG.md projektu` |
| Úkol | seznam úkolů | `- [ ] Poslat Janě podklady #web 📅 2026-12-12` |
| Čekám na někoho | seznam úkolů s tagem | `- [ ] Jana: schválení loga #web #čekám 📅 2026-12-15` |
| Termín s následky (platba, odevzdání) | úkol s datem + jedna událost v kalendáři | `📅 2026-12-20` a celodenní událost „Odevzdat manuál“ |
| Připomínka na čas | připomínky (viz bod 5) | „v 9:10 se zeptej, jestli odešla nabídka“ |
| Schůzka | kalendář + úkol na přípravu + po ní zápis (viz bod 6) | „út 10:00 call s klientem, připravit 3 otázky“ |
| Peníze | jen soukromá tabulka, v logu a úkolech **bez částek** | log: `zaplacena faktura za hosting`, částka jen v tabulce |
| Hláška, moment, nápad | poznámky / deník / nápady | `> „Tahle věta mi zůstala po poradě“ (6. 12.)` |
| Know-how | poznámka v knihovně s odkazem na zdroj | „jak exportovat PDF z Figmy bez ztráty fontů“ |
| Odkaz, článek | seznam ke čtení nebo výpisky | `- [ ] Článek o typografii (odkaz) #uceni` |

Pravidlo: **každý zápis se zpracuje, ne jen uloží.** Claude u každé poznámky rozhodne, kam patří, a vytáhne z ní, co v ní je: úkol, termín, připomínku, know-how. Jedna věta „ve čtvrtek musím poslat fakturu“ = úkol s datem, ne řádek v deníku.

## 2. Dvě místa a jejich formát
**Log dne** (jeden soubor nebo dokument na měsíc, den jako nadpis, nejnovější dole):
```
## 2026-12-09 (st)
- 09:10 až 09:40 · #web · ⏱ ~0,3 h · Patička: tři řádky na mobilu. Rozhodnuto: sítě do jednoho řádku → web/LOG.md
- ~14:00 · #doma · Objednaný servis kotle na 16. 12. → úkol s datem
```
- Jedna věc = jeden řádek: kdy, jedna oblast jako první tag, ⏱ tvůj čas, co se stalo, co se rozhodlo, odkaz.
- Detail patří do **deníku projektu** (`LOG.md` u projektu): nahoře „Stav teď“ (max 15 řádků), pod tím záznamy nejnovější nahoře. Další rozhovor přečte deník a naváže, i po zkrácení kontextu.

**Úkoly** (jeden seznam pro všechno, ne v každém projektu jiný):
```
- [ ] Text úkolu #oblast #čekám 📅 2026-12-12 ➕ 2026-12-09
    - poznámka: co je potřeba, odkud to přišlo
```
Syntax Obsidian Tasks funguje v gitu i v obyčejném dokumentu: `[ ]` otevřené, `[x]` hotové, `📅` termín, `➕` kdy vznikl. Kdo chce appku, ať je seznam pořád zdroj pravdy a appka jen pohled.

## 3. Kdy se zapisuje
1. **Hned**, když se něco rozhodne nebo vyřeší, ne až na konci. Konec rozhovoru často nepřijde (zavřené okno, plný kontext).
2. **Na konci velkého kroku** přepsat „Stav teď“ v deníku projektu.
3. **Večerní dosběr** (plánovaná úloha, jen kde ji tvůj Claude umí): projde dnešní rozhovory a commity, doplní chybějící řádky logu a úkoly, ke každému dni napíše „Na zítra“ (termíny a schůzky s odkazem na podklady). Vzor: `routines/vecerni-spravce.md`, cesty si uprav.
4. Kde Claude do logu nedosáhne (mobil, cizí chat), napiš poznámku do jednoho „inboxu“ a dosběr ji přenese.

## 4. Katalog a dohledatelnost
- **Jedna oblast na začátku řádku** (`#klient`, `#web`, `#doma`, `#zdravi`…), další tagy volně. Seznam oblastí krátký a stálý, nové jen když se něco opakuje.
- **Odkaz u každého řádku** (soubor, dokument, vlákno): log je rejstřík, ne archiv.
- **Datum v absolutním tvaru** (`2026-12-09`), nikdy „zítra“ nebo „minulý týden“.
- Dohledání je pak jedna otázka: „kdy jsme řešili font na webu?“ → Claude prohledá log a deníky a dá odkaz. V gitu `grep -rn "font" log/`, v dokumentu vyhledávání.
- Měsíční soubory, ne jeden nekonečný: rychlé čtení, snadný přehled „co jsem dělal v listopadu“.

## 5. Připomínání
Tři úrovně podle toho, jak moc to bolí, když se zapomene:
1. **Úkol s datem**: běžné věci. Ranní přehled ukáže, co je dnes a zítra.
2. **Časovaná připomínka v rozhovoru**: „v 9:10 se mě zeptej, jestli jsem poslal nabídku“. V Claude Code hook při každé zprávě (vzor scripts/pripominky.py (není v kopii): od času se každá session nejdřív zeptá, nejvýš jednou za 30 minut). Bez hooků: řádek v dokumentu Připomínky a v instrukcích „na začátku rozhovoru zkontroluj Připomínky, co je po čase, se zeptej“.
3. **Kalendář**: jen vážné věci s následky (schůzka, platba, právní nebo klientský termín), každá věc nejvýš jednou, žádné opakované série. Kalendář, který je plný drobností, přestaneš číst.

Notifikace z plánované úlohy často nedojde, když zrovna pracuješ v jiném okně. Připomínka v rozhovoru, kam stejně píšeš, funguje spolehlivěji.

## 6. Schůzky: všímat si a ptát se
Claude má poslouchat, kdy v rozhovoru padne schůzka, i mimochodem („zítra mám call s Janou“, „ve středu se vidíme s grafikem“, „minule jsme se domluvili“).

**Před schůzkou**, hned když o ní padne zmínka:
- zeptat se jednou větou, kdy a s kým, jestli ji nemá v kalendáři;
- založit úkol na přípravu (co si připravit, jaké otázky, jaký podklad vzít) a dát ho na den předem;
- do „Na zítra“ dát odkaz na podklady.

**Po schůzce**, první rozhovor po jejím termínu:
- zeptat se: „Jak dopadla schůzka s Janou? Máš poznámky nebo nahrávku?“;
- ze zápisu (i nadiktovaného chaosu) vytáhnout rozhodnutí, úkoly s termínem, kdo co slíbil (`#čekám`) a další krok projektu;
- zapsat řádek do logu a zápis do projektu (`docs/schuzky/RRRR-MM-DD.md` nebo sekce v dokumentu projektu).

Příklad: v pondělí napíšeš „ve čtvrtek mám s Janou předání loga“. Claude: založí úkol „připravit předávací PDF“ na středu a zeptá se, jestli má čtvrtek v kalendáři. V pátek ráno, než odpoví na cokoli jiného: „Jak dopadlo čtvrteční předání s Janou? Něco k úpravě?“ Z odpovědi vzniknou dva úkoly a řádek logu.

Večerní dosběr hlídá i opačný směr: schůzka v kalendáři nebo v poznámkách, ke které chybí zápis, se objeví v „Na zítra“ jako otázka.

## 7. Kolik práce jde s Claudem: čas z logu
Ke každé podstatné věci patří **⏱ tvůj vlastní čas**: zadání, čtení, komentáře, kontrola, odeslání. Ne doba, po kterou běžel Claude.
- Rozhovory běží souběžně, tvůj čas bývá zhruba polovina jejich rozpětí. Odhad značit `~`.
- Tvoje vlastní hodnota má přednost („natrackuj 2 h“).
- Klientské hodiny: večer z logu vznikne **návrh** řádku do výkazu klienta, ráno ho schválíš, opravíš nebo zahodíš. Do součtů jde jen schválené.

Součet za měsíc podle oblasti (Python, funguje na formátu z bodu 2):
```python
import re, collections
tot = collections.Counter()
for line in open("log/2026-12.md", encoding="utf-8"):
    m = re.search(r"·\s*(#[\w-]+).*?⏱\s*~?([\d,.]+)\s*h", line)
    if m:
        tot[m.group(1)] += float(m.group(2).replace(",", "."))
for tag, h in tot.most_common():
    print(f"{tag:12} {h:5.1f} h")
```
Bez gitu stačí říct Claudovi: „sečti ⏱ v logu za prosinec podle oblastí“. Kolik stojí samotné rozhovory (tokeny), počítá zvlášť `scripts/spotreba.py`.

Co z toho plyne: týdně vidíš, kolik času šlo do klientů, do vlastních projektů a do ladění systému. Když systém žere víc než práce, je to signál ubrat.

## 8. Tipy a pasti
- **Jeden seznam úkolů.** Úkoly roztroušené po projektech nikdo neprojde.
- **Bez částek, hesel a cizích osobních údajů** v logu a úkolech. Log se čte často a snadno se sdílí.
- **Tvoje slova doslova**, když jde o zadání nebo rozhodnutí. Shrnutí ztrácí nuance, kvůli kterým se k zápisu vracíš.
- **„Zapíšu na konci“ nefunguje.** Hook nebo pravidlo „po každém rozhodnutí řádek“ je spolehlivější než dobrá vůle.
- **Neprořezávaný log zůstane, neprořezávané úkoly ne.** Jednou týdně zavřít nebo smazat úkoly, které už neplatí.
- **Kalendář šetři.** Jedna událost na věc, opakování a připomínání patří do rozhovorů.

## 9. Do instrukcí (zkopíruj a uprav)
```
Paměť mezi rozhovory: log dne v <cesta nebo dokument>, úkoly v <cesta nebo dokument>.
- Po každém rozhodnutí nebo vyřešené věci hned přidej řádek do logu: čas, #oblast, ⏱ můj odhadovaný čas, co se rozhodlo, odkaz.
- Každý můj zápis zpracuj: úkol s datem do úkolů, termín s následky i do kalendáře (jednou), peníze bez částek.
- Když zmíním schůzku, zeptej se na čas a založ úkol na přípravu. První rozhovor po jejím termínu začni otázkou, jak dopadla, a ze zápisu vytáhni rozhodnutí a úkoly.
- Na začátku rozhovoru zkontroluj Připomínky; co je po čase, se nejdřív zeptej.
- Na požádání sečti ⏱ z logu za období podle oblastí.
```
