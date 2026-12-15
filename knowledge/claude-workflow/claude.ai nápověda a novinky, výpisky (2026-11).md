---
tema: Výpisky z nápovědy claude.ai a release notes (srpen až listopad 2026), co z toho nepoužíváme, co jde lépe a jaké jsou limity
zdroj:
  - https://support.claude.com/en/articles/12138966-release-notes
  - https://support.claude.com/en/articles/16761823
  - https://support.claude.com/en/articles/10167454-use-the-github-integration
  - https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects
  - https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context
  - https://support.claude.com/en/articles/12512180-use-skills-in-claude
  - https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them
  - https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
  - https://support.claude.com/en/articles/18534325
  - https://support.claude.com/en/articles/16923645
  - https://support.claude.com/en/articles/15811196-what-to-expect-with-claude-cowork-in-the-cloud
  - https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
  - https://code.claude.com/docs/en/routines
  - https://support.claude.com/en/articles/10166901-use-google-workspace-connectors
  - https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome
  - https://support.claude.com/en/articles/15672559-see-your-monthly-recap
  - https://claude.com/resources/articles/claude-duet
jistota: střední (stránky čtené 28. 11. 2026 přes WebFetch, část detailů v nápovědě chybí; označeno "ověřit")
aktualizovano: 2026-11-28
---

# claude.ai nápověda a novinky, výpisky (2026-11)

Značky: **nepoužíváme** (funkce, kterou Kuba nemá zapojenou), **používáme, jde lépe** (máme, ale jinak nebo slaběji), **limit** (omezení, které může rozbít to, co jsme postavili). Měřítko: `Cíl systému.md` (náhodná věta, dokumentace na pozadí, najdu cokoli, upozornění den předem).

## Projekty
- **limit, ověřit:** nový Claude (chat a Cowork v jednom) uvádí v omezeních "Add from GitHub isn't supported". Nejasné, jestli se týká i project knowledge; náš řádek v templates/_archiv/instrukce-pro-chatove-projekty.md (není v kopii) stojí na připojeném repu. https://support.claude.com/en/articles/16761823
- **používáme, jde lépe:** GitHub v projektu se synchronizuje jen ručně ("Sync now"), bez historie commitů. Po větší změně repa kliknout Sync, jinak projekt čte staré CLAUDE.md. Repo se musí vejít do kontextu, vybírat jen potřebné složky. https://support.claude.com/en/articles/10167454-use-the-github-integration
- **limit:** nad hranicí kontextu se projekt sám přepne do RAG (až 10x kapacita), Claude pak hledá úryvky a nemusí vidět celé CLAUDE.md. Malé jádro souborů drží projekt v kontextovém režimu. https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects
- **nepoužíváme:** soubory z Google Drive jdou přidat do Files soukromého projektu (ne sdíleného). https://support.claude.com/en/articles/10166901-use-google-workspace-connectors

## Skills
- **používáme, jde lépe:** vlastní skill se na claude.ai nahrává jako ZIP (Customize > Skills > + > Upload), složka skillu na vrcholu ZIPu, popis max 200 znaků, název složky = název skillu. Skilly z gitu tak jdou i do chatových projektů a Cowork. https://support.claude.com/en/articles/12512180-use-skills-in-claude
- **limit:** popisy našich skillů jsou delší než 200 znaků, na claude.ai je zkrátit. Tamtéž.

## Paměť a hledání v chatech
- **nepoužíváme, ověřit:** paměť se ukládá jako témata (Topics), jdou číst, upravovat a mazat v Settings > Memory, nebo říct "zapamatuj si". Každý projekt má vlastní paměť plus účetní paměť; přepínač "Use account memory" na projektu. https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context
- **nepoužíváme:** import paměti z jiných asistentů a export (experimentální). Tamtéž.
- **limit:** hledání v chatech uvnitř projektu vidí jen chaty toho projektu; mimo projekty vidí všechny chaty mimo projekty. Smazání chatu nesmaže z něj vzniklé paměti. Lokální Cowork paměť nepoužívá, cloudový ano. Tamtéž.

## Artefakty a databáze
- **nepoužíváme:** artefakt jako aplikace na Macu (beta, 24. 11.): vlastní okno, ikona, notifikace, zkratky, položka v menu baru, volitelně plný přístup k souborům. Kandidát: Kubova ranní přehled nebo úkoly s notifikací "zítra máš". Nejde u legacy artefaktů (před 16. 9.) a u artefaktů z typů. https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
- **nepoužíváme:** artefakt umí číst připojené aplikace (Google Calendar, Gmail, Slack, vlastní konektory) a volat Clauda na účet uživatele. dashboard nebo ranní přehled mohou ukazovat zítřejší kalendář naživo. https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them
- **limit:** databáze artefaktu max 100 MB a 25 000 dokumentů, soubory max 20 MB (SVG 2 MB), celkem 5000 souborů a 1 GB. Legacy artefakty jen 20 MB textu a zrušení publikace smaže data. Tamtéž.
- **používáme, jde lépe:** typ Data (dashboard) ukazuje u grafu dotaz a čas obnovy; přehled systému dashboard je ruční, šel by přestavět. Tamtéž.

## Claude Docs, Design, Slides
- **používáme:** Docs, Design a Slides jsou od 16. 9. v každé konverzaci včetně Claude Code. Vault inbox je doc, sedí. https://support.claude.com/en/articles/16923645
- **nepoužíváme:** posílání a ukládání souborů do připojených aplikací (beta, 24. 11.), třeba hotový export rovnou do Drive. https://support.claude.com/en/articles/18534325

## Cowork
- **limit, změna:** nový Claude slučuje chat a Cowork, nejde se vrátit; chybí větvení konverzace, přepínač web search, hledání starých Cowork úloh (jen podle názvu v Recents), Dispatch pro nové uživatele. Lokální soubory, vestavěný prohlížeč a computer use jen při otevřeném Claude Desktop. https://support.claude.com/en/articles/16761823
- **používáme, jde lépe:** cloudový Cowork běží i se zavřeným Macem a má paměť; pracovní soubory, které Claude nedoručí, po session zmizí. Pro Kubův cíl (zbavit se 11,5 GB VM) je cesta: Mac práce v Claude Code, cloud úkoly v cloudovém Coworku. https://support.claude.com/en/articles/15811196-what-to-expect-with-claude-cowork-in-the-cloud

## Rutiny (scheduled tasks)
- **limit, zlepšení:** dřívější denní strop (Pro 5, Max 15) nahradil hodinový: 100 plánovaných běhů za hodinu na účet, Run now a API 30 za hodinu na úlohu. Cron častější než hodina se odmítne. Běhy berou z běžného limitu předplatného, při souběhu může běh vypadnout ("limit for tasks at the same time"). https://code.claude.com/docs/en/routines
- **nepoužíváme:** spouštěče API (HTTP POST) a GitHub událostí (PR, release); úloha může klidně neběžet podle času. Tamtéž.
- **limit:** úloha pushuje do větví `claude/...`, pokud prompt neřekne jinak. Rutiny, které mají zapisovat do main (inbox do gitu), to musí mít v promptu výslovně. Tamtéž.
- **nepoužíváme:** z rutiny jde publikovat nový artefakt bez ptaní (soukromý). Tamtéž.
- **limit:** Cowork úlohy s konektorem na "Always ask" čekají na odpověď nebo doběhnou bez nástroje; úloha se složkou ("Require this computer") běží jen při zapnutém Macu. https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork

## Konektory
- **nepoužíváme:** Gmail (hledat, číst, koncepty, přílohy do 12 MB), Google Calendar (číst, vytvářet, volné termíny), Drive (hledat, číst text, ukládat). Klíč k "upozorní den předem": večerní správce nebo cloudová úloha čte zítřejší kalendář a maily od klientů. Akce mimo Auto mode chtějí schválení. https://support.claude.com/en/articles/10166901-use-google-workspace-connectors

## Research
- **používáme, jde lépe:** v novém Claudovi `/deep-research` nebo + > Research; web search se zapíná sám. https://support.claude.com/en/articles/16761823

## Claude in Chrome
- **používáme:** skilly fungují i v postranním panelu; uložené zkratky jdou plánovat (ikona hodin). Plánované úlohy nejspíš chtějí otevřený Chrome (jen z třetí strany, ověřit). https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome

## Mobil
- **používáme, jde lépe:** úlohy spuštěné na Macu se ukážou v mobilu, jde odpovídat a přesměrovat, i startovat. Nový vzhled (iOS 26+) od 20. 11. https://support.claude.com/en/articles/16761823

## Novinky srpen až listopad 2026 (výběr)
- 24. 11. Reflect (měsíční shrnutí, i ze sessions Claude Code a cloud Cowork), artefakty jako aplikace, soubory do připojených aplikací. https://support.claude.com/en/articles/15672559-see-your-monthly-recap
- 17. 11. kanály vydání Claude Desktop (Stable, Latest).
- 12. 11. Claude Meetings v Google Meet, jen Team a Enterprise.
- 21. 10. Claude Duet, proaktivní agent (Pro a Max, jen USA, waitlist). Přesně Kubova schopnost "upozorní den předem", z ČR zatím nedostupné, hlídat. https://claude.com/resources/articles/claude-duet
- 22. 9. Opus 5.5, 28. 9. Sonnet 5.5, 7. 10. Haiku 5.5; 7. 10. měsíční API kredity pro Max.
- 16. 9. nový Claude (chat a Cowork v jednom), Docs, Design, Slides všude.
- 25. 8. paměť v cloudovém Coworku, upravitelná témata.
Vše: https://support.claude.com/en/articles/12138966-release-notes
