# Uhkamallinnus

## Esimerkki 1: lajisuodatin linkissä (backlog 0003)

### Mitä olemme tekemässä?

- Lajin voi valita linkillä, esim. `?laji=PP`, ja linkin voi jakaa kollegalle.

### Mikä voi mennä pieleen?

- Ilkeämielinen kolmas osapuoli lähettää linkin, jossa on skripti. Se ajetaan linkin avaavan käyttäjän selaimessa.
- Linkkiin kirjoitettu teksti näkyy sivulla kuin osa raporttia, mikä voi näyttää valheellista tietoa käyttäjälle.
- Ajettava skripti voi kerätä selaimesta istuntotiedot (kirjautumistokenin) ja lähettää ne hyökkääjälle.

### Mitä aiomme tehdä asialle?

- Linkin arvo näytetään aina tekstinä, ei HTML:nä (tehty).
- Testi, joka varmistaa tämän (backlog 0013).

### Teimmekö riittävän hyvää työtä?

- Skriptin estäminen on mietitty. Testi puuttuu vielä.

## Esimerkki 2: vaarallisimmat risteykset (toimeksianto 02)

### Mitä olemme tekemässä?

- Selvittämässä vaarallisimmat risteykset datan perusteella korjausbudjetin esittämistä varten

### Mikä voi mennä pieleen?

- Ilkeä kehittäjä voi väärentää lähtödataa niin, että oman kaupunginosan risteykset korostuvat ja saavat oikeudettomasti korjausrahaa
- Ilkeä kehittäjä voi väärentää dataa tai laskentaa niin, että tietyn alueen risteyksiä ei korjata vaikka ne olisivat vaarallisia

### Mitä aiomme tehdä asialle?

- Kaikki muutokset tallennetaan versionhallintaan
- Vähintään toinen ihminen käy kaikki muutokset läpi ennen julkaisua

### Teimmekö riittävän hyvää työtä?

- Manuaalinen riippumaton tarkastus on hyvä asia mutta työlästä. Jatkossa syytä lisätä automaatiota sekä rajata oikeuksia itse lähtödatan muokkaamiseen.
- Uhka-arvio kattaa vain datan integriteetin. Ilkeä kehittäjä voi tehdä myös muita pahuuksia.

## Pohja: <toimeksianto tai ominaisuus>

### Mitä olemme tekemässä?

-

### Mikä voi mennä pieleen?

-

### Mitä aiomme tehdä asialle?

-

### Teimmekö riittävän hyvää työtä?

-
