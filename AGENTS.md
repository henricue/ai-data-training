# Onnettomuusraportti

Raportti Helsingin liikenneonnettomuuksista selaimessa. Vastaa suomeksi.

- `data/` – lähdeaineisto ja sen kuvaus
- `backend/` – Python-skripti, joka laskee raportin tiedostoon `public/report.json`
- `public/` – selaimessa avattava raporttisivu

## Säännöt
- Tarkista raportin luvut `data/README.md`:n tunnettuja lukuja vasten ennen kuin sanot työn valmiiksi.
- Älä kirjoita URL-parametreja tai datan arvoja sivulle `innerHTML`:llä, käytä `textContent`ia.
- Tehtävät ovat `backlog/`-kansiossa; päivitä tila samassa commitissa kuin työ.
- Älä muuta raakadataa (`data/onnettomuudet.csv`).

## Testit
- Aja testit: `python -m unittest discover -s tests -v` (Macissa `python3`).
- Aja testit ennen kuin sanot työn valmiiksi.
- Kun pyydetään TDD:tä, kirjoita ensin testi, aja se ja näytä, että se kaatuu. Toteuta vasta sitten.
- Älä muuta tai poista testiä saadaksesi sen menemään läpi. Jos testi on mielestäsi väärä, kysy ensin.
- Testit käyttävät pientä itse kirjoitettua testiaineistoa. Oikeaa dataa käytetään vain testeissä, jotka tarkistavat tunnetut luvut.
