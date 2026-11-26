# Onnettomuusraportti

## Tavoite

Selaimessa toimiva raportti Helsingin liikenneonnettomuuksista: kuinka paljon onnettomuuksia
on, miten määrä on kehittynyt ja millaisiin onnettomuuksiin ne liittyvät. Raportista on tarkoitus
tulla pohja myöhemmille kysymyksille, esimerkiksi pyöräilystä ja alueista.

## Tila

- Raportti laskee onnettomuudet vuosittain ja lajeittain (backlog 0001).
- Sivu näyttää tunnusluvut, vuosikaavion ja lajitaulukon (0002) sekä lajisuodattimen (0003).
- Data on päivitetty vuoteen 2025 asti (`data/README.md`).
- Koordinaatit luetaan (0004); kolmelta riviltä puuttuva koordinaatti ohitetaan. Alueellinen tarkastelu on vielä tekemättä.
- Luvut on tarkistettu `data/README.md`:n tunnettuja lukuja vasten (0006).
- Testit ovat kansiossa `tests/`. GitHub ajaa ne jokaiselle pull requestille (`.github/workflows/tests.yml`).

## Päätökset

- Python ilman lisäkirjastoja, jotta raportti toimii kaikilla koneilla ilman asennuksia.
- Backend kirjoittaa tiedoston `public/report.json`, ja sivu lukee sen. Myöhemmin JSON voidaan
  korvata rajapinnalla.
- Raakadataa ei muokata.

## Mistä jatketaan

- Raportti on ajettu uudelleen korjausten jälkeen, ja `public/report.json` on ajan tasalla.
- Uudet ominaisuudet tehdään testi ensin. Valitse toimeksianto (`toimeksiannot/`), rajaa siitä
  pienin ensimmäinen ominaisuus ja selvitä grillaamalla kolme tärkeintä asiaa ennen testejä.
  Valmiiksi rajattuja tehtäviä: 0007 (pyöräonnettomuudet vuosittain), 0011 (datan tarkistus),
  0012 (tunnetut luvut testiksi) ja 0013 (selaintesti, edistyneille).
- Uhkamallinnukset kirjataan tiedostoon `UHKAMALLINNUS.md`.
- Muutokset viedään mainiin pull requestilla, jonka joku muu katselmoi.
- Pyöräilykysymys jatkuu tehtävistä 0007–0010 (toimeksianto 1).
