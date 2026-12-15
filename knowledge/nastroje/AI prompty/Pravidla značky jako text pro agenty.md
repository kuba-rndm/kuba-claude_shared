---
typ: prompt
datum: 2026-11-17
zdroj: Radar 17. 11. 2026, Figma release notes (https://www.figma.com/release-notes/), TechCrunch (https://techcrunch.com/2026/11/10/adobe-adds-more-ai-to-its-products-and-launches-an-mcp/)
jistota: stredni
aktualizovano: 2026-11-17
---
# Pravidla značky jako text pro agenty

## Odkud
Figma agent je venku z bety a knihovny mu dávají pravidla v markdownu; Adobe pustil MCP pro Creative Cloud a Edits na Macu má MCP taky. Nástroje čtou značku jako text. [Figma release notes](https://www.figma.com/release-notes/) · [TechCrunch](https://techcrunch.com/2026/11/10/adobe-adds-more-ai-to-its-products-and-launches-an-mcp/)

## Postup
1. Vezmi jednu knihovnu nebo brand kit.
2. Nech z něj promptem níže sepsat pravidla v markdownu.
3. Dej je agentovi (Figma agent, Claude Design) a nech ho postavit jednu obrazovku nebo post.
4. Co udělá špatně, dopiš do pravidel jako zákaz nebo příklad.
5. Opakuj, dokud dvě různá zadání nevyjdou konzistentně.

## Použití
Předávka brand kitu klientovi nebo týmu, příprava systému na agentní produkci.

## Prompt
```
Z tohoto brand manuálu nebo knihovny [odkaz] sepiš pravidla pro agenta v markdownu: 1) účel značky v jedné větě, 2) ke každému komponentu kdy ho použít, kdy nikdy, jeden správný a jeden špatný příklad, 3) barvy a písmo jen jako názvy tokenů s pravidlem použití, 4) seznam zákazů (co agent nesmí měnit), 5) tři kontrolní otázky, které si agent položí před odevzdáním. Kde manuál nic neříká, napiš otevřenou otázku a nic nevymýšlej.

```

Původ: Vault inbox (soukromý artefakt), záznam 17. 11. 2026 · Radar.
