---
typ: nastroj
datum: 2026-11-09
zdroj: https://obsidian.md/changelog/2026-10-22-desktop-v1.14.5/, https://obsidian.md/changelog/2026-11-02-desktop-v1.15.0/, https://obsidian.md/changelog/2026-11-03-desktop-v1.15.1/
jistota: vysoka (fakta z changelogu), nizka (dopad na zapis agentu)
puvod: radary 2026-10-30 a 2026-11-06
aktualizovano: 2026-11-09
---
# Obsidian 1.14.5 a 1.15: co se mění

## Fakta
- **1.14.5 (22. 10. 2026)**: Electron 43.7.5 na 43.8.3, několik důležitých bezpečnostních oprav. Changelog žádá reinstalaci aplikace, ne jen auto-update.
- **1.15.0 (stabilní 2. 11., early access od 22. 10.)**: URI a CLI příkazy pro přidání obsahu pod nadpis (append, prepend). Bases s přeřaditelnými filtry. Mermaid přes knihovnu Pele (zoom, pan, barvy z tématu). iOS: hlasový zápis v Quick Capture.
- **1.15.1 (3. 11.)**: řazení výsledků „Relevance", hledání bez ohledu na diakritiku, rychlejší start a indexace velkých vaultů, na mobilu Web viewer a PDF export.
- Změna chování: „Allow URI callbacks" je nastavení per zařízení (nesynchronizuje se). Otevření neznámých typů souborů z odkazů se ptá na potvrzení.

## Proč mě to zajímá
- Append pod nadpis = agent může zapsat do Deníku přesně pod sekci, bez přepisování souboru.
- Hledání bez diakritiky = čeština konečně funguje.

## Zkusit
- [ ] Ověřit verzi 1.15.1 (reinstalace kvůli bezpečnosti 1.14.5).
- [ ] Ručně vyzkoušet jeden append pod nadpis přes URI do testovací poznámky. Teprve pak to dát do skillu obsidian-vault.

## Hypotéza (nízká jistota)
CLI append nahradí ruční editaci souborů při zápisu agenta. Nezkoušeno.
