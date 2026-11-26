---
status: todo
priority: low
---
# Testaa lajisuodatin selaimessa (edistyneille)

Lajin voi valita linkillä (`?laji=PP`). Varmista, että suodatin toimii ja että linkkiin
kirjoitettu HTML näkyy sivulla tekstinä eikä suoritu (`?laji=<b>testi</b>`).

Pyydä ensin agenttia kokeilemaan sivua selaimessa. Muuta tarkistus sitten testiksi, joka jää
repoon, esimerkiksi sivuksi `public/tests.html`, joka testaa `app.js`:n toimintaa selaimessa
ilman asennuksia.

## Valmis, kun
- Testi tarkistaa, että `?laji=PP` näyttää vain pyöräonnettomuudet.
- Testi tarkistaa, että `?laji=<b>testi</b>` näkyy sivulla tekstinä.
