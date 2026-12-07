---
tema: Jak stavět paměť agentů: vrstvy, co ukládat, co ne, a co z toho pro naše repa
zdroj: Anthropic Engineering "Components of agent memory" (Lance technik klienta, 6. 11. 2026, https://www.anthropic.com/research/components-of-agent-memory), přečteno celé 16. 11. 2026; projekt Second brain, claude/15
jistota: vysoká (co článek tvrdí), střední až nízká (přenos na Kubův systém)
aktualizovano: 2026-11-26
---

# Paměť agentů (Anthropic, komponenty)

## Model v kostce [důkaz, z článku]
Vrstvy zdola: 1 přepisy (prohledávatelný log), 2 paměťové poznámky psané Claudem, 3 reprezentace (wiki), 4 vkládaný kontext v každé relaci (index typu MEMORY.md; Claude Code načte jen prvních 200 řádků nebo 25 KB). "Dreaming" je offline průchod: porovná poznámky s přepisy jako zdrojem pravdy, opraví je, sloučí duplicity, postaví wiki, ořeže horní vrstvu.

## Naměřené [důkaz, autorské benchmarky, malé vzorky, jen modely Anthropicu, bez replikace]
- Paměť pomáhá silným modelům hodně, slabším málo, dokud nedostanou pokyn "čti paměť před odpovědí a testuj teorie".
- Pravidlo "zapisuj jen selhání" silnějším modelům uškodilo.
- Agent s malou složkou (cíl a další krok) dopadl líp než agent se stovkami souborů.
- Oprava chybné poznámky při "dreamingu" odblokovala úlohu, bez ní se agent zasekl.
- Wiki plus vyhledávání porazilo samotnou wiki i samotné hledání a šetřilo tokeny; zisk hlavně u syntézy přes víc dokumentů, u jednoduchých dohledání žádný.
- Sdílená stránka psaná víc agenty ztratila asi čtvrtinu faktů; jeden zapisovatel na stránku a doslovné citace držely všechno.

## Doporučení použitelná u nás [praxe]
- Agentovi říct, k čemu paměť je, ne jak přesně zapisovat. Slabším modelům krok "přečti paměť".
- Neukládat, co prostředí ukáže samo (stav souborů). Ukládat, co vzniklo prací: strategie, ověřená pravidla a jak byla ověřena, pasti.
- Horní vrstva malá: index s odkazy (`CLAUDE.md`, README rozcestníky), detaily níž.
- Jeden zapisovatel na jednu stránku (u nás: jeden tab na projekt ve Vault inboxu, jedna session na soubor).
- Doslovné citace tam, kde záleží na přesnosti.

## Co článek neřeší
Zapomínání (jen ořezávání), lidskou kontrolu (u nás doslovné citace a zákaz mazání bez Kuby) a to, že chybná poznámka se propaguje do každé relace.

## Hypotéza k ověření [hypotéza, nízká]
Večerní správce jako "dreaming": porovnat poznámky s původním zdrojem a navrhnout opravy, ne je rovnou psát. Stavět jen, když na reálném případu ušetří čas.
