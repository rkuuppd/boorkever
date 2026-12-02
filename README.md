# Boorkever

Een 2D-graafspel in de browser: boor de diepte in, verzamel ertsen, verbeter je kever en reis naar andere planeten.

**Spelen:** https://rkuuppd.github.io/boorkever/

Werkt op pc (toetsenbord), telefoon en iPad (aanraakknoppen).

## Opslaan

Je voortgang wordt in je eigen browser bewaard. Wil je verder spelen op een ander apparaat, bewaar je opslag dan in het spel als bestand (menu, *Opslag als bestand*) en laad dat bestand op het andere apparaat.

## Nieuwe versie zetten

`bron/boorkever.html` is het spel zoals het op claude.ai staat. `index.html` wordt daaruit gebouwd door `tools/build.py`, met een laadscherm ervoor (het opbouwen van de wereld duurt op een telefoon even). Een nieuwe versie zet je erop met:

```sh
sh tools/update.sh /pad/naar/boorkever.html "Wat er nieuw is"
```

GitHub Pages werkt de site daarna binnen een minuut bij.
