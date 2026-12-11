---
zdroj: Vault inbox, záložka Dílna (sběr 26. 11. 2026), finální prompt pro Claude Code na appku Minutka, 20. 10. 2026
jistota: střední (jestli a jak dopadl v Claude Code, nevím)
aktualizovano: 2026-11-29
---

# Blok „Design skills“ do build promptu pro Claude Code

Odstavec, který do build promptu přenese Kubovy designové skilly a zároveň nechá vyhrát konvence platformy. Pro každou appku nebo web stavěný v Claude Code. Pro web nahraď HIG a SwiftUI konvencemi webu nebo design systémem klienta. Celá kostra promptu: `../../workflows/appka-s-claude-code.md`.

```text
DESIGN SKILLS
Before designing or restyling any screen, load and follow the design skills installed in this environment (designing-visuals and frontend-design, if present). They are written for web and print, so take the principles (one dominant element per screen, strong scale contrast, a restrained accent, critique of the rendered result) and let Apple's Human Interface Guidelines and SwiftUI conventions win on any conflict. After each screen: render it in the simulator, critique it against those skills, fix the top three problems, then show me.
```
