---
zdroj: post na sociálních sítích (27. 11. 2026) se seznamem 7 rep; ověřeno přes GitHub API a README 27. 11. 2026
jistota: vysoká (repa existují, obsah čtený), střední (doporučení, nic nevyzkoušeno)
aktualizovano: 2026-11-27
---

# Anthropic repa na GitHubu

Post tvrdí, že tým Anthropicu dal na GitHub svá nastavení Claude Code. Repa existují, ale nejcennější slib („jejich nastavení“) je zatím skoro prázdný.

| Repo | Co to je | Pro nás |
|---|---|---|
| [claude-code-playground](https://github.com/anthropics/claude-code-playground) (947 hvězd) | DevRel ukázky: hooky, CLAUDE.md, settings, osobní workflow, mody. Sami píšou „není to best practice“. | Složky jsou zatím jen README, obsah žádný. Sledovat, až přibudou skutečné CLAUDE.md. |
| [skills](https://github.com/anthropics/skills) (201k) | Oficiální skilly: Word, PDF, slidy, tabulky, skill-creator | Už máme (anthropic-skills). Užitečné jako vzor stavby skillu, `standards/skilly.md`. |
| [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) (48k) | Oficiální adresář pluginů | Odsud máme Figma a Slack. Katalog jde procházet přes SearchPlugins. |
| [launch-your-agent](https://github.com/anthropics/launch-your-agent) (1,4k) | Skill: rozhovor → spuštěný Claude Managed Agent na API s plánem | Pro zakladatele produktů s API klíčem. Pro nás ne, plánované úlohy na Macu dělají totéž bez API. |
| [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (37k) | Pluginy pro obory: marketing, design, sales, finance, legal, small-business, enterprise-search… | Marketing, design a brand-voice už máme. Viz níže. |
| [claude-quickstarts](https://github.com/anthropics/claude-quickstarts) (21k) | Startovní aplikace (support bot, finance, autonomous coding) | Odsud je vzor harnessu pro dlouhé běhy (`workflows/smycka-na-projektu.md`). Jinak pro vývojáře. |
| [prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) (40k) | Kurz psaní promptů | Reference. Naše pravidla už jsou v CLAUDE.md a skillu prompt-architect. |

## Co z toho stojí za zkoušku
- **enterprise-search:** jeden dotaz prohledá všechny připojené nástroje (Gmail, Drive…) a složí odpověď se zdroji. Přímo řeší mezeru z knowledge/claude-workflow/Cíl systému.md (není v kopii): maily a Drive se neindexují. Gmail a Drive tu jako konektory máme. [hypotéza: na našich datech nevyzkoušeno]
- **small-business:** 44 skillů a router. Celý ho neinstalovat, překrýval by naše úkoly a peníze. Vzít inspiraci ze tří: `proposal-builder` (nabídky), `invoice-chase` (upomínky faktur), `contract-review` (smlouvy). Přečíst jejich SKILL.md a nápady vložit do našich postupů.
- **productivity, operations:** neinstalovat, náš systém úkolů a logu dělá totéž.

## Poučení
Virální seznamy přehánějí: ze sedmi rep tři už máme, jedno je zatím prázdné a dvě jsou pro vývojáře. Před instalací vždy ověřit obsah, ne jen název.
