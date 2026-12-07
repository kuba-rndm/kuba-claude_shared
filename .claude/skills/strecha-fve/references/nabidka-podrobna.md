# Detailed offer deck (dodavatel level): nineteen slides

Built automatically after the plan confirmation whenever the inputs contain consumption data
(15-min profile, or monthly or yearly consumption with a price per kWh): SVJ, companies, or a
family house that sent invoices. Without consumption data the intro deck (`nabidka-slidy.md`) is
built instead. One deck per job, never both. Proven on an SVJ with three flat roofs (4. 11. 2026).
With only yearly or monthly consumption, run bilance.py on a flat profile scaled to that total and
say so on the spotreba slide; skip the den slide if the day shape is unknown.

Templates: `assets/nabidka-podrobna/deck.json` and `assets/nabidka-podrobna/slides/*.html`, same
format and setup as the intro deck (Slides type, klient z FVE design system, files written with
the file tool, publish index plus cover first). Each template's `<aside>` says what fills it.

## Order and what feeds each slide

| Slide | Feeds from | Skip when |
|---|---|---|
| cover | detailed axonometry with callouts (fasady_rovna.py for flat roofs), confirmed plan | never |
| kdo | fixed, `{{IMG_EKOSYSTEM}}` = assets/brand/ekosystem.png | never |
| navrh | plan + bilance.py (offered variant) | never |
| spotreba | bilance.py `rocni_spotreba_ean`, hourly means of the profile | no consumption data |
| strechy | rovna.py or vypocet.py faces, clean axonometry | never |
| rozmisteni | `blok_<X>_navrh.svg` or `plocha_<X>.svg` | one small face (strecha covers it) |
| varianty | bilance.py variants (battery sizes, more OM) | no consumption data |
| den | bilance.py `den_<id>.svg` | no consumption data (use vyroba.svg shape instead) |
| bilance | bilance.py `mesice_<id>.svg` | no consumption data |
| panely | panel datasheet (verified figures, version in the footer), `{{IMG_PANEL}}` = assets/brand/clanek_zadni_kontakty.png for back-contact cells | no datasheet, or the panel is not a selling point |
| konstrukce | procedure JSON or XY | never |
| cena | customer's comparison sheet rows if sent; all prices XY until klient z FVE | never |
| navratnost | bilance.py benefit split; payback XY without price | no consumption data |
| nabijecka | the standard charging slide; slots as in `nabidka-slidy.md`, headline by segment | never |
| financovani | only verified loan or subsidy facts | nothing verified and nothing asked |
| prubeh, servis | fixed | never |
| rozhodnuti | K ověření + variants the customer decides | never |
| dalsi | what we need, what we do, contact XY | never |

Numbers: every figure from `vysledek_*.json`, labelled odhad where bilance used an estimate.
Speaker notes are readable by anyone with the link: internal figures (customer's own budget,
names of klient z FVE people, raw calculations) go in the plan or the chat, never in the notes of a
deck that will be shared.
Footer numbers follow the final order; renumber when a slide is skipped. Run `nahled.py`.
