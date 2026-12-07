---
zdroj: Vault inbox, záložka Dílna (sběr 26. 11. 2026), první zápis do 00 Inbox 23. 11. 2026
jistota: vysoká (jeden zápis)
aktualizovano: 2026-11-29
---

# Obsidian vault: zápis z Claude

Pravidla zápisu (co kam, osobní vrstva) drží skill `obsidian-vault`. Tady jen technika.

## Zápis přes shell s pojistkou proti přepsání [praxe]
- Složku vaultu si Claude vyžádá sám přes `device_request_folder_access` s přesnou cestou; Kuba ji nemusí přidávat v desktopové appce. Po schválení je v `device_bash` na `$HOME/mnt/<název složky>`.
- Novou poznámku psát Python heredocem s `assert not os.path.exists(p)` před vytvořením. Pravidlo „nikdy nemaž ani nepřepisuj“ tak hlídá kód, ne paměť.

[[Obsidian markdown cheatsheet]]
