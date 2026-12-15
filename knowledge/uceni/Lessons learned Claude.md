---
typ: know-how
tema: lessons learned, prace s Claudem
datum: 2026-11-10
zdroj: vlastni
jistota: stredni
aktualizovano: 2026-12-08
---
# Lessons learned Claude

Co se pokazilo nebo zadrhlo při práci s Claudem a co příště jinak. Nejnovější týden nahoře. Původ: Vault inbox (soukromý artefakt).

## Týden 8. 12. 2026
- designové studio AI balíčky, rozcestník a landing page (vlákno 8. 12. u Asset Studia): Kuba chtěl vedle sebe tři jednotky (pěchota, střelec, jízda) v různých stylech, Claude nejdřív ukázal řadu epoch a srovnání sedlo až na druhý pokus. Příště: „ukaž panáčky vedle sebe“ znamená srovnat art direction (pixel art nebo ne, paleta, nálada, technika), ne obsah; u srovnávací řady se nejdřív ujasnit, co je proměnná.
- designové studio AI balíčky (vlákno 4. 12. u Asset Studia, odvážnější varianta): mlýn a hrad jako ukázka stylu působily moc historicky, Kuba chtěl obyčejný motiv (dům, panáček, strom). Příště: na ukázku stylu brát neutrální běžný motiv, aby klient neřešil námět místo stylu.
- designové studio AI balíčky (vlákno 23. 11. u Offer Visuals): odeslaný komentář se zpracoval až 2. 12., když se Kuba zeptal, jestli je hotový. Příště: při každé práci na artefaktu nejdřív projít otevřená vlákna odeslaná Claudovi a začít nejstarším.
- designové studio AI balíčky: 8. 12. přibyly tři komentáře bez Send to Claude (karty a nody v rozcestníku, ilustrace v Offer Visuals, katalogizace v Paper Check), takže zůstávají ležet. Příště: po review poslat vlákna Claudovi jedním klikem, nebo je vložit do konverzace; je to čtvrtý týden se stejným vzorcem.
- Kalendář 2027 (vlákna 7. 12.): Kuba chtěl abstraktní fotky bez celých lidí a stránky rozložené na hýbatelné prvky, ne vložené jako jeden obrázek; z 21 tipnutých fotek od konkrétního člověka pak část smazal. Příště: v Design artefaktu skládat stránky z prvků a u odhadu autorství fotek rovnou napsat, že jde o tip, a poprosit o album.
- dashboard: verze a rozkliky (vlákno 7. 12.): přehled zakázky má mít kroky stavby značky v jednom řádku, samostatné výstupy zvlášť a podrobnosti až v detailu. Příště: do karty přehledu dávat jen jeden řádek průběhu a „u koho to teď leží“, zbytek do rozkliku.

## Týden 1. 12. 2026
- Vizuály nabídky FVE pro rodinný dům (vlákno 26. 11.): dům v axonometrii byl rozpadlý, protože skript ho skládal jen z ploch střechy; Claude dům překreslil, přidal do skillu nový skript a pravidlo a napsal, které fotky chybí. Příště: když se vizuál rozpadá, hledat příčinu v generátoru a opravit skill, ne jen jeden obrázek, a rovnou říct, jaké podklady by pomohly.
- designové studio AI balíčky (vlákno 23. 11. u produktové LP) je druhý týden ve stavu čeká na odpověď. Příště: odeslané vlákno bez odpovědi po 48 hodinách otevřít v konverzaci ručně, samo se nezpracuje.
- Noční aktualizace dashboardu 30. 11. zase skončila za 4 sekundy jako proběhlá a `claude/dashboard-log.md` v projektu chybí třetí týden; prompt úlohy i dashboard mají úpravu z 1. 12. Příště: ráno po úpravě zkontrolovat, jestli log vznikl; když ne, spustit úlohu ručně s připojeným Macem a přečíst chybu. (seznam naplánovaných úloh, projekt)
- Vault inbox: třídění do Obsidianu je od 28. 11. vypnuté a nahradila ho nedělní úloha Vault inbox do kuba-claude (29. 11. proběhla); prompt radaru ale pořád počítá se středečním tříděním. Příště: když se rutina nahradí, projít i prompty úloh, které na ni odkazují. (seznam naplánovaných úloh)

## Týden 24. 11. 2026
- Kuba v designové studio AI balíčky (vlákno 23. 11. u Produktová LP: produktová LP) napsal, že use case je moc úzký: rozdělit na dva produkty a ke každému 1 až 2 vymyšlená ukázková workflow, ať se v tom najde i klient bez střech. Vlákno je odeslané Claudovi a do dneška bez odpovědi. Příště: produktovou stránku psát od širšího problému a ukázkových workflow, ne od jedné zakázky; a odeslaná vlákna kontrolovat do druhého dne.
- V SVJ : vizuály (vlákno 20. 11.) šla úprava detailu do 12 minut a Claude ji rovnou propsal i do slidu nabídky, s poznámkou, že reálné rozmístění určuje výpočet. Příště: změnu ve vizuálu hned propsat do všech výstupů, kde se opakuje, a oddělit, co je ilustrace a co technická pravda.
- Noční aktualizace dashboardu 23. 11. zase skončila za 3 sekundy jako proběhlá a claude/dashboard-log.md v projektu pořád neexistuje, druhý týden po sobě. Příště: tohle už není náhoda; projít s Kubou nastavení úlohy (připojený Mac, dostupné nástroje), jinak dashboard žije ze starých dat. (seznam naplánovaných úloh, projekt)
- Třídění vault inboxu 18. 11. trvalo podle seznamu úloh taky 3 sekundy, ale záznamy z minulého týdne v docu značku [zapsáno 18. 11.] mají. Příště: délka běhu sama nic neříká, kontrolovat výstup (značky v docu, log), ne čas. (Vault inbox, seznam naplánovaných úloh)
- Na klient z FVE (design systém, vlákno 23. 10. u Colors) a minuly-projekt brand kit (7 vláken ze 13. a 14. 10.) leží otevřené komentáře neodeslané Claudovi, takže je nikdo neviděl. Příště: neodeslaný komentář je jen poznámka pro sebe; co má Claude udělat, poslat přes Send to Claude, a jednou týdně projít otevřená vlákna.

## Týden 17. 11. 2026
- Kuba napsal, že vizuální explorace se nesmí schovávat, naopak si zaslouží vlastní sekci; noční odhad stavu je řadil mezi testy, které se sbalují dole. Příště: explorace jsou výstup, ne podklad; schovávat jen logy a podpůrné dokumenty a cokoli typu Design nebo s explorací v názvu řadit rovnou mezi explorace. (přehled systému: dashboard, vlákno u Soubory, 14. 11.)
- „Tohle je final“: dokument Spolupráce měl podle nočního odhadu stav pracovní, Kuba ho označil jako finální. Příště: automatický stav je jen odhad, ruční označení od Kuby má přednost a musí být uložené tak, aby ho noční běh nepřepsal. (přehled systému: dashboard, vlákno u dokumentu Spolupráce, 14. 11.)
- Nová pravidla (explorace, ruční výjimky) se zapsala do stránky, ale prompt úlohy dashboard: noční aktualizace dat pořád počítá stav podle starých regexů z 10. 11. Příště: po změně pravidla na stránce zkontrolovat i prompt rutiny a poslat Kubovi návrh změny ke schválení, ať pravidla žijí na jednom místě. (přehled systému: dashboard, vlákna z 14. 11., seznam naplánovaných úloh)
- Noční aktualizace dashboardu 16. 11. skončila za 3 sekundy jako proběhlá a soubor claude/dashboard-log.md, do kterého má zapisovat, v projektu neexistuje. Příště: „proběhl“ neznamená „udělal práci“; kontrolovat i výstup (log, nová data), nejspíš chyběl připojený Mac. (seznam naplánovaných úloh, projekt)
- V obou odpovědích z 14. 11. zase zaznělo „Stránku jsem neotevřel“, přestože minulý týden vzniklo pravidlo dělat po změně layoutu screenshot. Příště: lesson z minula propsat do pravidel projektu nebo dashboardu, jinak se opakuje. (přehled systému: dashboard, vlákna z 14. 11.)

## Týden 10. 11. 2026
- „Dostaneš ta čísla vedle nadpisu?" Claude je nejdřív dával vedle nadpisů dlaždic, Kuba myslel hlavní nadpis stránky. Příště: „nadpis" bez upřesnění = hlavní nadpis nad menu; když to není jasné, zeptat se na konkrétní prvek, než se layout předělává dvakrát. (přehled systému: dashboard, vlákno Agenti s reálným případem)
- Tečky u dlaždic souborů nic neznamenaly, velikost byla náhodná, a Kuba je četl jako stav. Příště: každý barevný nebo tvarový prvek musí nést význam a stejná značka musí být ve filtru, aby fungoval jako legenda. (přehled systému: dashboard, vlákno u dlaždic Soubory)
- Kuba chtěl u signálů další krok na klik; vzniklo tlačítko Zkopírovat prompt a Otevřít, pravidlo se zapsalo do projektu, protože noční rutinu nejde změnit bez schválení na Macu. Příště: každý signál na dashboardu rovnou s akcí a nové pravidlo zapsat i tam, kam sahá rutina, ne jen do kódu. (přehled systému: dashboard, vlákno 17 dní bez zápisu)
