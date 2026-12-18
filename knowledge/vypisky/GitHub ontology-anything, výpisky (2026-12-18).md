---
zdroj: https://github.com/gogoymh/ontology-anything (README načtený 18. 12. 2026 přes gh), post na X, který Kuba poslal 18. 12. 2026
jistota: střední (čísla jsou z README autora, nezávisle neověřená)
aktualizovano: 2026-12-18
---

# Ontology Anything: soubory na graf znalostí

**Co to je.** Open source nástroj v Rustu (Apache 2.0, založený 6. 12. 2026, kolem 1 200 hvězd 18. 12.). Z jakéhokoli souboru, složky nebo URL (PDF, Office, tabulky, kód, chaty, obrázky, audio, video) vytáhne entity (lidi, firmy, události) a vztahy mezi nimi. U každého faktu drží zdroj: stránku, řádek, buňku, čas ve videu.

**Co je na tom jiné než „AI shrň mi dokumenty“** [praxe, podle README]
- Co jde přečíst bez modelu (tabulky, JSON, kód, kalendáře, chaty), přečte Rust bez volání AI. Zbytek pošle LLM.
- Fakt z modelu zůstane jen tehdy, když Rust najde jeho citaci ve zdroji; jinak jde do `held` s důvodem. Proti halucinacím, ne další shrnutí.
- Schéma (typy, vztahy) si dáš sám, i obyčejnými větami, nebo ho odvodí ze sloupců.
- Výstup: JSON, Neo4j, Mermaid (GitHub ho rovnou nakreslí), záznamy pro MCP; běží i lokálně přes Ollama.
- Autor uvádí F1 0,62 na vztazích proti 0,26 u prostého promptování a 0 nepodložených faktů z 2 757 [hypotéza: čísla autora, neověřeno].

**K čemu by to bylo Kubovi** [hypotéza]
- Večerní správce hledá „souvislosti napříč repy“ ručně čtením. Graf lidí, firem a projektů z gitu (LOGy, schůzky, rozhodnutí) se zdrojem u každé vazby by to zlevnil a dal by se ptát „kdo se kde potkal“.
- Klientský kickoff: hromada podkladů od klienta (prezentace, tabulky, nahrávky) → mapa lidí, produktů a vztahů s odkazem na stránku. Pozor na NDA: jen lokální model, nic ven.
- Zatím nezkoušeno; vyzkoušet na jedné složce, např. `prace/<klient>/` offline režimem bez API klíče.
