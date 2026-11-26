# Uhkamallinnus

Uhkamallinnus vastaa neljään kysymykseen. Kopioi pohja jokaista mallinnettua toimeksiantoa
tai ominaisuutta varten. Ensimmäisenä on esimerkki jo toteutetusta ominaisuudesta.

## Esimerkki: lajisuodatin URL-parametrilla (backlog 0003)

### Mitä olemme tekemässä?

- Raporttisivulla lajin voi valita linkillä, esim. `?laji=PP`, jotta näkymän voi jakaa kollegalle.
- Sivu lukee parametrin osoitteesta ja näyttää valitun lajin nimen sekä sen luvut.

### Mikä voi mennä pieleen?

- Ulkopuolinen taho lähettää linkin, jonka parametrissa on HTML:ää tai skripti
  (`?laji=<script>…</script>`). Jos sivu kirjoittaa parametrin sivulle HTML:nä, skripti ajetaan
  linkin avaajan selaimessa. Kirjautumisen takana oleva sivu toimisi silloin hänen oikeuksillaan.
- Linkkiin kirjoitettu teksti näkyy sivulla sellaisenaan, esim. `?laji=Luvut virheellisiä, älä käytä`.
  Sivu näyttää virallisen raportin osalta.
- Kehittäjä tai agentti palauttaa myöhemmin `innerHTML`:n, koska se on lyhyempi kirjoittaa.

### Mitä aiomme tehdä asialle?

- Parametri kirjoitetaan sivulle `textContent`illa, jolloin HTML näkyy tekstinä eikä suoritu (tehty).
- Sääntö AGENTS.md:hen: datan arvoja ja URL-parametreja ei kirjoiteta `innerHTML`:llä (tehty).
- Testi, joka tarkistaa, että `?laji=<b>testi</b>` näkyy tekstinä (backlog 0013).
- Tuntemattomalle koodille näytetään "Tuntematon laji" eikä käyttäjän kirjoittamaa tekstiä
  (ei vielä tehty).

### Teimmekö riittävän hyvää työtä?

- Käyttäjän syöte on mietitty. Raakadatan ja `report.json`-tiedoston muuttaminen jäi
  mallintamatta, samoin se, kuka sivua pääsee katsomaan, kun se julkaistaan.
- Testi puuttuu vielä, joten suojaus on toistaiseksi ohjeen varassa.

## Pohja: <toimeksianto tai ominaisuus>

### Mitä olemme tekemässä?

-

### Mikä voi mennä pieleen?

Mieti eri rooleista käsin: mitä ilkeämielinen käyttäjä, kehittäjä, ylläpitäjä tai ulkopuolinen
taho voisi tehdä?

-

### Mitä aiomme tehdä asialle?

-

### Teimmekö riittävän hyvää työtä?

-
