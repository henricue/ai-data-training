---
status: todo
---
# Tarkista data ennen laskentaa

Jos datassa on odottamaton arvo (esimerkiksi vakavuus `3`, laji `XX` tai vuosi `20x4`), raportti
laskee nyt hiljaa väärin. Laskennan pitää pysähtyä selkeään virheilmoitukseen, joka kertoo rivin
ja arvon. Sallitut arvot ovat `data/README.md`:n sarakekuvauksessa.

## Valmis, kun
- Testi näyttää, että väärä vakavuuskoodi, laji tai vuosi pysäyttää ajon ja että virheilmoitus
  kertoo rivinumeron.
- Oikea data menee läpi kuten ennenkin: raportin luvut eivät muutu.
