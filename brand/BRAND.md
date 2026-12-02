# Skolappar – varumärkesguide v1.0

Allt vi bygger ska kännas som **samma familj**: samma papper, samma lugn, samma stora knappar – men olika färg per ämne så att ett barn känner igen appen på långt håll. Guiden gäller appar, katalogbilder, OG-bilder och dokumentation.

## 1. Idén i en rad

**Ett varmt papper, en tydlig färg, stora händer.** Inget blink, inga gula stjärnor som skriker, ingen "spelhall". Apparna ska kännas som ett bra arbetshäfte – inte som en kasinoapp.

## 2. Färg

Neutralerna är varma (inte blågrå), eftersom varma ytor är lugnare på iPad i klassrum med mycket ljus.

| Roll | Hex | Används till |
|---|---|---|
| Papper | `#faf7f2` | Sidbakgrund |
| Papper sänkt | `#f3eee6` | Fält, progress-spår |
| Kort | `#ffffff` | Kort och paneler |
| Bläck | `#14181f` | Brödtext och rubriker |
| Dämpad | `#5b6472` | Sekundär text |
| Linje | `#e7e2d9` | 1 px-kanter i stället för skuggor |

Ämnesaccenter – samma mättnad, olika kulör. En app använder **ett** accent och håller sig till det.

| Ämne | Hex | Appar |
|---|---|---|
| Matematik | `#2563eb` | Geogeniet, MatteMästaren, MultiplyMagic, Räkneverkstan |
| Svenska/läsning | `#d6367f` | Wordris, Läsresan |
| Språk/glosor | `#0e9488` | Glosboken |
| NO/teknik | `#16a34a` | – |
| SO | `#e2662a` | – |
| Kod | `#7c3aed` | Kodäventyret |
| Lek/pussel | `#f0a500` | Brickpussel |

Semantik: rätt `#15803d` på `#e8f7ee`, fel `#b91c1c` på `#fdeceb`, varning `#b45309` på `#fdf1e3`. Aldrig rött för "fel svar" utan att också visa rätt svar i text – barn som inte läser siffror ska höra/see vad som hände.

Kontrast: brödtext mot papper håller AAA (>7:1), accent mot vitt håller AA för stora rubriker. Accentfärg används **aldrig** som textfärg på papper under 20 px.

## 3. Typografi

**Fredoka** (SIL Open Font License), bundlelokalt i varje app under `/fonts/` –
inga Google Fonts. Fredoka har enskiktade `a` och `g`, samma former barnet själv
skriver, och rundade, öppna former som är lätta att skilja åt på en iPad. Inter,
som guiden använde tidigare, har tvåskiktade `a`/`g` och är gjort för vuxna
gränssnitt.

| Roll | F–3 | 4–6 | 7–9+ | Vikt |
|---|---|---|---|---|
| Skärmtitel | 32–44 px | 28–40 px | 26–36 px | 700 |
| Sektionsrubrik | 22 px | 20 px | 20 px | 600 |
| Brödtext | 18 px | 17 px | 16 px | 500/400 |
| Sekundär | 15 px | 14 px | 14 px | 400 |
| Etikett | 13 px | 12 px | 12 px | 600 |

Ett typsnitt för alla åldrar – åldern styr storlek och ordmängd, aldrig
typsnittet. Kursiv används inte; betoning görs med vikt.

En rad text är max 60 tecken på iPad. Siffror i poäng/tid sätts i `font-variant-numeric: tabular-nums` så att de inte hoppar.

## 4. Form, yta, rörelse

- Radius: kort 24 px, knappar 16 px, piller 999 px, ikonplatta 28 %.
- Skuggor är låga och varma: `0 1px 2px rgb(20 24 31 / .06)` och `0 10px 30px -14px rgb(20 24 31 / .28)`. Kanten gör jobbet, inte skuggan.
- Rörelse: 120–180 ms, `ease-out`. Ingen bounce, ingen parallax. Respektera `prefers-reduced-motion`.
- Tryck: `scale(0.98)` + inner skugga. Aldrig mer än 2 % – det ska kännas som en fysisk knapp, inte som en fjäder.

## 5. Touch och iPad (det viktigaste)

- Minsta träffyta **52×52 px**, minsta avstånd mellan två träffytor **12 px**. Tummen på en 7-åring är större än en muspekare.
- Ingen `user-scalable=no`. Ingen dubbeltryck-zoom: `touch-action: manipulation` på allt klickbart.
- Ingen hover-only information. Allt som syns vid hover ska också synas annars.
- Drag-och-släpp ska ha ett tryck-alternativ (tryck först, tryck sedan på målet).
- Landskap och porträtt ska båda fungera; inget innehåll får kräva scrollning i sidled.
- Ljud är opt-in med en tydlig av-knapp. Inget ljud före första trycket (iOS blockerar ändå).
- `env(safe-area-inset-bottom)` i botten på alla skärmar med fasta knappar.

## 6. Ikoner och familjemärket

Ikonen är en **platta**: accentgradient, vit versal, och en liten pappersfärgad prick uppe till höger. Pricken är familjetecknet – den finns på alla appar och gör att en elev kan se att två appar hör ihop.

```
python3 /opt/data/projects/skolappar-brand/icon.py \
  --out public --letter G --accent "#2563eb" \
  --title "Geogeniet" --tagline "Lär dig former med Geo" --chips "F–3,Geometri,Gratis"
```

Ger `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png` och `og.png` (1200×630, samma layout för alla appar: platta + ordmärke uppe till vänster, titel, underrubrik, piller, fotrad).

## 7. Röster och texter

- Till barnet: kort, konkret, imperativ. "Dra bokstaven till ordet." Inte "Nu ska du få prova att…".
- Till vuxen (lärare/förälder): vad övas, hur länge, vad som sparas. Aldrig säljande.
- Fel ska låta som hjälp: "Nästan! Titta på den första bokstaven." Inte "Fel!".
- Inga engelska låneord där ett svenskt finns: "resultat" inte "score", "poäng" inte "points".

## 8. Vad vi aldrig gör

- Reklam, spårning, kakor, tredjeparts-CDN, inloggning för barn.
- Röda blinkningar, countdown-timers som stressar, "streaks" som straffar frånvaro.
- Lila-blå gradienter med neon, emoji som enda ikonografi, Comic Sans-lookalike.
- Låsta funktioner bakom betalning. Allt i appen är spelbart.

## 9. Checklista före publicering

1. `tokens.css` inkopplad eller tokens kopierade som CSS-variabler.
2. Ikoner och `og.png` genererade med `icon.py`, samma accent som ämnestabellen.
3. Alla träffytor ≥ 52 px, testade med touch-emulering i 1024×768 och 390×844.
4. Ingen horisontell scroll i någon av de vyerna.
5. `<meta name="theme-color">` = accentfärgen, `<html lang="sv">`, titel + beskrivning + JSON-LD på plats.
6. Fotrad: `Gratis · ingen inloggning · fungerar på iPad`.
7. Spelat igenom hela appen en gång på iPad-mått och en gång på mobil.