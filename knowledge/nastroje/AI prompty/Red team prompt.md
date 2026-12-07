---
typ: prompt
datum: 2026-11-09
zdroj: Threads @the.prompt.professor (10 Claude prompts, 8. 11. 2026) + vlastni uprava
jistota: stredni (praxe, zadny doklad)
agent: Strateg a red team
aktualizovano: 2026-11-09
---
# Red team prompt

## Poučení
- Holý prompt typu „argumentuj proti mně" bez kontextu dá obecné námitky.
- Funguje líp: konkrétní kritik (role, motivace, co ztratí), námitky seřazené podle váhy a otázka, co by kritika přesvědčilo.
- U modelů s rozšířeným přemýšlením je „přemýšlej hluboce" z velké části zbytečné.
- Prompt na trendy bez webového hledání vymýšlí trendy.

## Šablona
```
Tady je [strategie / koncept / nabídka]: [vložit]
Kontext: [klient, cíl, rozpočet, termín, mantinely]

Hraj [konkrétní kritik: např. finanční ředitel klienta, který tenhle rozpočet musí obhájit / nejsilnější konkurent / skeptický zákazník].
1. Dej 5 nejsilnějších námitek, seřazených podle toho, jak moc by to shodilo.
2. U každé: na jakém předpokladu stojí a co by ji vyvrátilo.
3. Co by tě přesvědčilo, že to je dobře?
4. Jedna věc, kterou bys na mém místě změnil hned.
Neuhlazuj, nechval.
```

## Kam dál
Kandidát do agenta Stratég a red team. Nejdřív vyzkoušet na reálné nabídce (studio interiérů, klient z FVE) a zapsat, co prošlo.
