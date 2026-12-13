# Uutta Portabilizerissa

## v11.9

- Ohjelman uudet tekstit on käännetty kaikille käyttöliittymän kielille
- Qt-ikkuna: venäjäksi jääneet otsikot, painikkeet ja valintaikkunat käännetään nyt

## v11.8

- Qt-ikkuna: tila R (radikaali) toimii nyt suoraan uudessa ikkunassa, vanhaa ei tarvitse avata. Versio vaihdetaan "Versiot"-välilehdellä, ikkuna muuttuu punaiseksi ja ennen lähteen poistamista pyydetään vahvistus. Useat kansiot tai levyt annetaan "Tiedosto tai kansio" -kentässä merkillä " | " eroteltuina (R-tilassa painike "Kansio..." lisää kansion luetteloon). Pikakuvake "Portabilizer (R)" avaa Qt-ikkunan suoraan R-tilassa
- Qt-ikkuna: tausta "Aallot" (pehmeät aallot kuin pelikonsolien näytönsäästäjissä, ilman alkua tai loppua; oletus, vaihdettavissa väriläikkiin). Painike "Täysi tila" on siirretty ikkunan kulmasta "Ulkoasu"-välilehdelle, ja sen nimi on nyt "Vanha versio"
- Qt-ikkuna: animoitu tausta. Painike "Lisää animoitu kuva" (GIF, WebP, APNG); halutessa leikkeen loppu häivytetään pehmeästi alkuun, jottei saumaa näy. Leike ladataan muistiin noin 256 MB:n rajalla
- Pikakuvake: työpöydän kuvakkeet päivitetään sen luomisen jälkeen, ja jos luonti epäonnistui, syy kirjoitetaan lokiin
- GOG:n X-Ray-pelit: pelin kieli (ääninäyttely ja tekstit) sijoitetaan kansiosta `languages` kansioon `localization`, kuten asennusohjelma tekee. Ilman tätä peli kaatui introssa mustaan ruutuun
- Työn lopussa lokissa näkyy, kauanko kukin vaihe kesti
- Nopeampi virustarkistus: itse arkistoa ei tarkisteta (siitä purettu sisältö tarkistetaan, ennen kuin mitään siitä suoritetaan), eikä jo tarkistettua `Extracted_archive`-kansiota tarkisteta lopussa uudelleen
- GOG-asennusohjelman X-Ray-pelit: peli sulkeutui heti käynnistyksen jälkeen, koska tiedostosta `fsgame.ltx` puuttuvat tallennusten ja lokien polut (asennusohjelma lisää ne). Portabilizer lisää ne nyt itse, aiempi tiedosto säilytetään nimellä `fsgame.ltx.orig`. Jo koostetulle kansiolle suorita tila "Vain Launch.bat"
- Ulkoisen virustorjunnan (MalwareTrace ja muut) liittäminen protokollalla 1-10, joka on kuvattu tiedostossa `docs/ANTIVIRUS_PROTOCOL.md`: Portabilizer lähettää sille tiedostoja (`--check <path> --json`), jatkaa tuloksella "puhdas", keskeyttää tuloksella "epäilyttävä" (avaa virustorjunta / jatka omalla vastuulla / pysäytä) ja pysähtyy uhan kohdalla. Jos virustorjuntaa ei ole tai se ei vastaa protokollan mukaisesti, Microsoft Defender -tarkistus toimii kuten ennenkin

## v11.7

- Julkaisuarkisto sisältää nyt kansion `source`, jossa on lähdekoodi: jos tietokone estää tiedoston `Portabilizer.exe`, `Portabilizer.bat` käynnistää ohjelman itse Pythonilla (aiemmin se ilmoitti, että `portabilizer_v8.py` puuttuu)
- Qt-ikkuna: kielen vaihtamisen jälkeen se käynnistyy uudelleen Qt:ssä (aiemmin avautui vanha ikkuna); kieliluettelo on luettavissa millä tahansa teemalla
- Uusi valintaruutu "X-Ray: korvaa fsgame.ltx vakiotiedostolla" (molemmissa ikkunoissa, valitsin `--force-fsgame`): varakeino, jos peli ei käynnisty tiedoston fsgame.ltx polkujen takia, jotka vaihtelevat jakeluiden välillä. Aiempi tiedosto tallennetaan nimellä fsgame.ltx.orig, datakansio luodaan polkuun App\\_appdata_
- Qt-ikkuna: lisätty välilehdet "Diagnostiikka", "Versiot" (päivitysten tarkistus), "ISO-levykuva" ja "Kieli". Kieli on nyt käytössä myös uudessa ikkunassa. Tila R ja "Useita levyjä" avataan painikkeella "Täysi tila"
- X-Ray-pelit: jos tiedoston `fsgame.ltx` datakansiota (`$app_data_root$`: tallennukset, lokit, asetukset) ei ole, Portabilizer luo sen. Ilman sitä peli sulkeutui heti käynnistyksen jälkeen virheeseen `assertion failed: path_exist($app_data_root$)`. Jo koostetulle kansiolle suorita tila "Vain Launch.bat"
- Qt-ikkuna: samat asetukset kuin täydessä ikkunassa. "Ulkoasu": teemat (myös omat ja punaiset R:lle), "Oma väri", käyttöliittymän koko, ikkunan läpinäkyvyys, värien sovittaminen kuvaan. "Muunnin": käynnistystila (UAC) ja valintaruudut (TGA PNG-muotoon, koko näytön optimointien poistaminen käytöstä, ylimääräisten poisto, NTFS-pakkaus). Uudet tekstit ovat toistaiseksi vain venäjäksi
- Portabilizer.exe avaa nyt uuden Qt-ikkunan (PySide6 on sisäänrakennettu exe-tiedostoon). Painike "Täysi tila" avaa vanhan ikkunan kaikkine välilehtineen, josta "Ulkoasu" -> "Uusi ikkuna (Qt)" vie takaisin. Vanhan ikkunan voi avata suoraan valitsimella `--classic`; R-versio avautuu vanhaan ikkunaan. Jos Qt ei käynnisty, avautuu vanha ikkuna
- Uusi Qt-ikkuna: välilehti "Historia" (toista, käynnistä, pikakuvake, kopion ja lähteen poistaminen)
- Vanhan ikkunan taustakuva täyttää nyt koko ikkunan leveys- ja korkeussuunnassa (rajataan reunoista, mukautuu kokoa muutettaessa) eikä näy enää pienenä valkoisella
- Kokeellinen uusi Qt-ikkuna (`Portabilizer-qt.bat`, vaatii PySide6:n): välilehdet "Muunnin" ja "Ulkoasu", läpikuultavat elementit, oma kuva tai liikkuva tausta. Vanha ikkuna pysyy pääikkunana, uutta ei vielä ole sisällytetty tiedostoon `Portabilizer.exe`
- "Oma väri": ikkunan tausta saa todella valitun värin, neutraali tausta ei ole enää punertava
- Vanhan ikkunan "Ulkoasu": käyttöliittymän koko, ikkunan läpinäkyvyys, taustakuva värien sovituksella
- Uudet tekstit ovat toistaiseksi vain venäjäksi
- GOG-asennusohjelmat, joissa peli on tiedostoissa `-1.bin`, `-2.bin` (RAR-osat): tiloissa "Automaattinen" ja "Vain purku" Portabilizer purkaa ne itse, suorittamatta asennusohjelmaa ja ilman järjestelmänvalvojan oikeuksia
- Virustarkistus Microsoft Defenderillä: ennen työn alkua tarkistetaan lähdetiedosto (osineen ja `.bin`-tiedostoineen) tai kansio, ja purkamisen jälkeen tarkistetaan tulos. Sisäkkäinen asennusohjelma tarkistetaan ennen sen suorittamista
- Uhan löytyessä tiedostot voi poistaa, siirtää karanteeniin (Defender päättää) tai jatkaa silti toisen vahvistuksen jälkeen. Jos tarkistus epäonnistuu, sitä ei lasketa tulokseksi "puhdas": ohjelma kysyy, jatketaanko
- Komentorivillä: `--on-threat=stop|delete|quarantine|continue` (oletus `stop`, `continue` vaatii valitsimen `--yes`) ja `--unscanned-ok`
- Uudet tekstit ovat toistaiseksi vain venäjäksi

## v11.6

- X-Ray 1.5 -pelit: oletusohjaimet kirjoitetaan koostamisen aikana tiedostoon `_appdata_\user.ltx`, joten näppäimet toimivat heti, ilman että asetuksiin tarvitsee mennä ja painaa "Oletus". Jo määrittämiäsi ohjaimia ei muuteta
- Pieniä teknisiä korjauksia ja muutoksia

## v11.5

- Inno Setup / ISDone -repackit: jos ISDone näytti virheikkunan (esimerkiksi `Runtime error 202`) mutta paluukoodi pysyi nollana, purku katsottiin onnistuneeksi: ohjelma muisti kokoonpanon tiedostossa `archives.cfg` ja poisti työkansion. Nyt tällainen ajo lasketaan epäonnistuneeksi, ja työkansio `ISDone_work` säilytetään tutkimista varten
- Jos Windows ei salli koostetun purkajan suorittamista (WinError 5, "Access is denied"), lokissa näkyy nyt selkeä selitys käsittämättömän virheen sijaan: tietokoneilla, joiden käytäntö kieltää uusien ja muokattujen ohjelmien suorittamisen, ISDone-repackin purkaminen on mahdotonta. Siirrettävä kansio on tehtävä toisella tietokoneella ja siirrettävä

## v11.4

- Unreal Engine -pelit Development-koosteena (exe kansiossa `Binaries\Win64` ilman `-Shipping`-osaa nimessä) tunnistetaan nyt samoin kuin Shipping: `Launch.bat` käynnistää projektin exe-tiedoston suoraan, ei juuren käynnistintä, joka pyytää asentamaan DirectX:n ja Visual C++:n järjestelmään (umpikuja tietokoneella ilman järjestelmänvalvojan oikeuksia)
- Jos lähde on Unreal-projektikansio ja sen vieressä on kansio `Engine`, Portabilizer ottaa molemmat: projektikansio (alkuperäisellä nimellään) ja `Engine` ilmestyvät kansioon `App`. Jos vieressä ei ole `Engine`-kansiota, lokiin ja raporttiin tulee varoitus: ilman sitä peli sulkeutuu heti käynnistyksen jälkeen, joten valitse koosteen juuri (kansio, jossa on sekä `Engine` että projektikansio) tai sen arkisto

## v11.3

- Inno Setup / ISDone -repackien arkistojen salasana löytyy automaattisesti: jos asennusohjelman vieressä on ulkoisia arkistoja (`.bin`) eikä `archives.cfg`-tiedostoa ole, Portabilizer poimii asennusskriptin asennusohjelmasta työkalulla `innounp`, etsii siitä salasanan ja kirjoittaa tiedoston `archives.cfg` asennusohjelman viereen. Löydetyt vaihtoehtoiset salasanat kirjoitetaan lokiin. Purku jatkuu sen jälkeen itsestään
- Repackien purku ei enää epäonnistu muistin takia: srep-ohjelman asetusta `Memory` tiedostossa `cls.ini` ei pienennetä (arvolla 50% purku epäonnistui virheeseen "broken compressed data")
- Lähteenä voi käyttää valmista ohjelma- tai pelikansiota ilman asennusohjelmaa: se kopioidaan kansioon `App` edistymispalkin ja keskeytysmahdollisuuden kera, pää-exe löydetään tavalliseen tapaan (voit määrittää oman, myös täydellä polulla kansion sisällä). Asennusohjelman sisältävä kansio käsitellään kuten ennenkin
- Painikkeen "Useita levyjä..." viereen on lisätty painike "Valitse kansio...": kansio valitaan siirrettäväksi eikä avata arkistona
- X-Ray 1.6 -moottorin pelit (joissa on `xrRender_R4.dll`): jos pelin asetustiedostoa `_appdata_\user.ltx` ei vielä ole, sellainen luodaan DirectX 11 -renderöijällä. Vanha DirectX 9 -renderöijä ei pysty kääntämään varjostimia joillakin näytönohjaimilla (todennettu integroidulla Intel UHD 630:lla), ja peli sulkeutuu näytönohjainvirheeseen. Olemassa olevaa `user.ltx`-tiedostoa ei muuteta; jos kortti ei tue DirectX 10/11:tä, aseta siihen vain `renderer renderer_r1`
- Purkumoottorien virheikkunoiden teksti on jälleen luettavissa lokissa: kyrilliset kirjaimet eivät enää muutu kysymysmerkeiksi

## v11.2

- Toiminut arkistokokoonpano (`arc.ini`) muistetaan tiedostossa `archives.cfg`: seuraavalla kerralla sitä kokeillaan ensin, eikä turhia epäonnistuneita yrityksiä virheikkunoineen enää tule
- Purkumoottorien virheikkunat luetaan ja suljetaan automaattisesti, ja niiden teksti menee ohjelman lokiin; ilmoituksen "pakkausmenetelmää ei tueta" kohdalla ohjelma siirtyy itse seuraavaan kokoonpanoon
- Julkaisukooste upottaa nyt exe-tiedostoon vielä yhden purun aputyökalun (`innounp.exe`), aivan kuten `innoextract.exe` ja 7-Zip upotettiin aiemmin

## v11.1

- Jos vanhan moottorin pelistä puuttuu tiedosto `fsgame.ltx` (asennusohjelman skripti luo sen asennuksen aikana, joten puretussa muodossa sitä ei ole), Portabilizer luo vakiotiedoston pelin juureen. Ilman sitä tällaiset pelit kaatuivat käynnistyksessä ilmoitukseen `Cannot open file "fsgame.ltx"`. Tallennukset ja lokit menevät silloin kansioon `App\_appdata_` eli siirrettävän kansion sisään. Kokoonpano on testattu yhdellä pelillä; jos sinulla on aito tiedosto, laita se luodun tilalle
- Älykkäämpi pää-exen valinta kansiossa, jossa on kymmenkunta tiedostoa: etusijalla on exe, jonka nimi vastaa ohjelman nimeä; jos on sekä 32-bittinen että 64-bittinen kopio, otetaan 64-bittinen; editorit, määritystyökalut ja palvelimet siirretään jonon loppuun. Valintaa pyydetään vain, kun ehdokkaat ovat todella tasaveroisia
- Kansioita `redist`, `prereq`, `directx` ja vastaavia pidetään apukansioina: niissä olevia asennusohjelmia (esimerkiksi `D3D11Install.exe` Steam-versioissa) ei luulla peliksi, ja ne luetellaan järjestelmäkomponenttien raportissa
- Testiohjelmat (`testapp`) sekä kansioiden `dedicated`, `server`, `editor` exe-tiedostot siirretään jonon loppuun: peleissä, joiden `bin`-kansiossa on useita exe-tiedostoja, pääohjelma valitaan ilman lisäkysymyksiä
- Inno-asennusohjelman osien tarkistus (`name-1.bin`, `name-2.bin`…): puuttuvat, tyhjät ja vajaasti ladatut osat nimetään lokissa ennen purun alkua
- Jos kansiosta `App` löytyy järjestelmäkomponenttien asennusohjelmia (Visual C++, PhysX, DirectX, OpenAL, .NET), tuloksen viereen luodaan `Install_redist.bat`: se asentaa ne hiljaisesti yksi kerrallaan (kerran, järjestelmänvalvojana, pelitietokoneella)

## v11.0

- Suosituspaneeli ei enää vaikene epäonnistumisen jälkeen: tapauksiin "asennusohjelmaa ei löytynyt levyiltä" ja "asennus epäonnistui" on vihjeet, ja jos valmista vihjettä ei ole, paneeli kertoo sen ja ohjaa lokiin
- Siirrettäväksi muuntamisen jälkeen ohjelma kertoo, onko kansiossa `App` järjestelmäkomponenttien asennusohjelmia (PhysX, Visual C++, DirectX, .NET): ne on asennettava kerran sillä tietokoneella, jolla pelaat, ja siihen tarvitaan järjestelmänvalvojan oikeudet
- Arkisto, jossa ei ole ohjelmaa eikä asennusohjelmaa vaan pelkkiä levykuvia (`.iso`), käsitellään nyt pelilevyjen sarjana: levykuvat puretaan numerojärjestyksessä ja niistä etsitään asennusohjelmaa. Aiemmin tällainen arkisto päättyi virheeseen "Pää-exeä ei löytynyt"
- Valintaruutu "Poista koko näytön optimoinnit käytöstä (vanhat pelit)" (`--nofso` komentorivillä): sen avulla vanhat pelit eivät enää mustu tai välky Windows 10/11:ssä. `Launch.bat` asettaa pelille yhteensopivuuskerroksen vain suorituksen ajaksi, rekisteriä ei muuteta eikä järjestelmänvalvojan oikeuksia tarvita. Jos exe käyttää DirectDraw'ta tai Direct3D 8:aa, lokiin ja suosituksiin tulee vihje ottaa asetus käyttöön
- InstallShield: ryhmien, kuten `Common<Name>`, alikansio päätellään nyt cabinet-rakenteesta (tyhjä samanniminen ylimmän tason kansio), ei vain kahdelle tunnetulle ryhmälle. Skripti `setup.inx` on salattu, joten tämä on arvaus: ohjelma mainitsee siitä lokissa. Tunnetut `CommonBundles` ja `CommonSettings` toimivat kuten ennenkin
- 110 uutta ilmausta on käännetty kaikille ohjelman kielille (virhevihjeet, muuntamisen jälkeinen raportti, yhteensopivuusruutu, tila "Useita levyjä", NTFS-pakkaus ja muuta). Aiemmin ne näytettiin venäjäksi
- `.pyc`-tiedostot ja `__pycache__`-kansiot on poistettu repositoriosta ja `.gitignore` on lisätty: Pythonin välimuisti ei enää päädy committeihin
- "Muunnin"-välilehden asetusrivit (tila, käynnistys, valintaruudut) rivittyvät uudelle riville, jos ikkuna on kapea: aiemmin osa ruuduista leikkautui eikä näkynyt

## v10.9

- Teknisiä muutoksia

## v10.8

- Varatiedostot `Portabilizer.bat` ja `Portabilizer (R).bat` ovat fiksumpia. Ne käynnistävät tiedoston `Portabilizer.exe`, ja jos tietokone estää sen (`Access is denied` koulujen ja työpaikkojen tietokoneilla), ne kertovat siitä ja avaavat Portabilizerin itse Pythonilla. Tämä vaatii asennetun Pythonin Tkinterillä sekä tiedoston `portabilizer_v8.py` niiden vieressä, alikansiossa `source`, kansiossa `..\source` tai yhtä tasoa ylempänä (käynnistin sijoittaa lähdetiedostot itse kansioon `source`)
- `build.bat` ja julkaisuprosessi ottavat nämä bat-tiedostot kansiosta `assets\bat`, joten `dist` ja arkisto sisältävät samat tiedostot
- Ohjelman versio on korjattu: julkaisu 10.7 oli koostettu numerolla 10.6

## v10.7

- Teknisiä muutoksia

## v10.6

- Teknisiä muutoksia

## v10.5

- 7-Zipin virhe "Cannot create symbolic link" (macOS/Linux-arkistot) ei enää keskeytä purkua, jos se on ainoa epäonnistumisen syy: Windows ei luo tällaisia linkkejä ilman järjestelmänvalvojan oikeuksia, mutta muut tiedostot puretaan ja se riittää
- Varakäynnistys: `Portabilizer.bat` ja `Portabilizer (R).bat` ovat nyt tiedoston `Portabilizer.exe` vieressä. Joillakin rajoitetuilla tietokoneilla (esimerkiksi työkoneilla) exe ei avaudu kaksoisnapsautuksella mutta avautuu bat-tiedoston kautta

## v10.4

- Uusi asennusohjelmatyyppi: InstallShield-levy (`setup.exe` + `data1.hdr` + `data1.cab`, `data2.cab`...). Tiedostot luetaan suoraan cabinet-arkistoista, suorittamatta asennusohjelmaa ja ilman järjestelmänvalvojan oikeuksia; jokaisen tiedoston MD5 tarkistetaan. Levyltä otetaan vain peli (ilman DirectX:ää, Adobe Readeria, TeamSpeakia ja muita kieliä), PhysX:n kaltaiset asennusohjelmat sijoitetaan kansioon `App\_redist` ja asennetaan kerran pelitietokoneelle

## v10.3

- Levypelit ja uudet asennusohjelmatyypit: usean levyn peli yhtenä tehtävänä "Tiedosto"-kentän vieressä olevalla painikkeella "Useita levyjä...". Lisää kansiot, arkistot (zip, 7z, rar) ja iso-levykuvat yksi kerrallaan, järjestyksellä ei ole väliä. Levyt asetellaan työkansioon latinalaisilla nimillä (Disc1, Disc2...), mikä poistaa polkujen kyrillisten kirjainten aiheuttaman virheen 1311. Lähdekansioita ei muuteta (työkopio tehdään kovilla linkeillä). Levytaulukon sisältävä asennusohjelma löytyy automaattisesti, toisen levyn .cab-tiedostot liitetään automaattisesti; työkopio poistetaan onnistuneen koostamisen jälkeen
- Jokaisesta levystä koostetaan levykuva `Discs\<label>.iso`, ja taltioiden nimet (TRAOD1, TRAOD2) otetaan asennusohjelmasta eikä kansioiden nimistä
- Pelilevy, jonka msi-tiedostossa ei ole taltion nimeä, tunnistetaan msi-tiedoston vieressä olevasta Setup.exe/AutoRun.exe-tiedostosta; levyn msi etsitään ennen tavallista asennusohjelmaa. Yksittäinen kansio (pelilevy) "Tiedosto"-kentässä käsitellään samalla tavalla kuin yksittäinen levy
- Asetustiedostot, jotka asennusohjelma kirjoittaa INI-komennoilla (IniFile-taulukko), luodaan levyn muunnoksen aikana. Eräässä pelissä tämä on `Locale.ini`: ilman sitä peli sulkeutui virheeseen `Failed to load 'Locale.ini'`. Tiedoston `Registry\keys.txt` rekisteriavain otetaan kohdasta `SOFTWARE\...` eikä tiedostokytkennöistä
- Uusi tyyppi: Relic-asennusohjelma (gameInst.exe + Data\Install.lua). Peli asetellaan suoraan kansiosta Data asennusohjelman luettelon mukaan (tiedostot ja .zip), ilman levyn 8 GB:n kopiota ja suorittamatta tiedostoa gameInst.exe; jokaisen tiedoston MD5 tarkistetaan. Rekisteri (HKCU) kirjoitetaan ja VC++ 2005 SP1 -ajonaikainen ympäristö lisätään. Toimii myös arkiston sisällä olevalle levylle: tiedostot siirretään (MD5-tarkistuksen jälkeen), ja tarvittava vapaa tila on suunnilleen pelin koko. Tuoteavainta ei sisällytetä levykuvaan; jos peli vaatii verkkoaktivoinnin Relicin palvelimilla, joita ei enää ole, sisältö voi jäädä lukituksi
- DirectX ja Visual C++: Visual C++ 2005 ja 2008 (side-by-side): ohjelma lukee exe-tiedoston manifestin, selvittää, mikä Microsoft.VC80/VC90-versio CRT:stä tai OpenMP:stä tarvitaan, ja jos sitä ei ole järjestelmässä (WinSxS), sijoittaa sopivan kokonaisuuden dx-kansiosta pelin viereen. Järjestelmänvalvojan oikeuksia ei tarvita. Jos vaadittua versiota ei ole saatavilla, loki ja huomautukset kertovat, mikä se on. Sisäänrakennettuina: VC80 8.0.50727.762 (x86), 8.0.50727.6195 (x86, x64), VC90 9.0.30729.6161 (x86, x64) sekä niiden OpenMP
- Uudet moduulit pzp_lzx.py ja pzp_cab.py: LZX-pakattujen cab-tiedostojen (vcredist, msi, exe-paketit) luku puhtaalla Pythonilla. tools/collect_sxs.py kerää kokonaisuudet tiedostoista vcredist_*.exe, msi, merge modules ja zip kansioon dx: uuden version lisäämiseksi anna sille tarvittava vcredist
- Puuttuvia DirectX/VC++-kirjastoja etsitään exe-tiedoston lisäksi myös sen vieressä olevista dll-tiedostoista (eräässä pelissä moottorin dll tarvitsee tiedoston `d3dx9_30.dll`). DX_fix.bat ottaa huomioon pelin bittisyyden (x86/x64) ja sijoittaa vain puuttuvat kirjastot (aiemmin se otti aina x64:n ja kopioi kaikki 101 tiedostoa, mikä rikkoi 32-bittiset pelit)
- Kansiota dx etsitään myös tiedoston Portabilizer.exe vierestä, ei vain exe-tiedoston sisältä; build.bat varoittaa, jos dx:ää ei löydy
- Tila R ja tuloksen koko: tila R toimii kansioiden ja usean levyn kanssa. Todennetun onnistumisen jälkeen lähdekansiot ja -tiedostot (arkistoista kaikki osat) sekä väliaikaiset kopiot poistetaan. Levyn juurta ja käyttäjän kansioita (Downloads, Desktop, Documents) ei koskaan poisteta. R-tilassa Relic-levyä ei kopioida vaan se siirretään kansioon App. "Versiot"-välilehden kuvaus ja vahvistusikkunan vihje on päivitetty
- Kaksi valinnaista valintaruutua päävälilehdellä (oletuksena pois, valinta muistetaan). "Poista ylimääräiset": poistaa kansiosta App VC++/DirectX/.NET-asennusohjelmat, asennuksen poisto-ohjelmat, msi-apu­tiedostot ja muunkieliset Readme-tiedostot (englanninkielinen jää), pelin dataan ei kosketa. "Pakkaa kansio NTFS:llä": compact /c, läpinäkyvä pelille, järjestelmänvalvojan oikeuksia ei tarvita; ohitetaan muilla kuin NTFS-levyillä
- Muuta: pelin kuvakaappaukset: valintaruutu "Pelin kuvakaappaukset: TGA PNG-muotoon poistumisen jälkeen" (oletuksena pois). Muunnos suoritetaan vasta pelistä poistumisen jälkeen, vain tämän pelin kaappauksille, alkuperäiset säilytetään, 60 sekunnin aikarajalla. Se poistetaan käytöstä poistamalla `Screenshots_PNG.txt` tiedoston Launch.bat vierestä
- build.bat: jos Pythonia ei löydy ja kansiossa python_installer (tai tools tai build.bat-tiedoston vieressä) on asennusohjelma python-*.exe, koostaminen tarjoutuu asentamaan sen nykyiselle käyttäjälle ilman järjestelmänvalvojan oikeuksia. Valmis Portabilizer.exe ei tarvitse Pythonia. Itse asennusohjelma ei kuulu repositorioon

## v10.2

- Levypelit: pää-exeksi valitaan pelin paikattu kooste (TRAOD_P4.exe) tiedoston `Launcher.exe` sijaan: ilman järjestelmänvalvojan oikeuksia käynnistin sulkeutuu ääneti, ja Launch.bat "ei tehnyt mitään"
- Levykuva `Discs\<label>.iso` luodaan nyt myös silloin, kun peli oli arkiston sisällä (aiemmin se ohitettiin, koska asennusohjelman kansio oli tuloskansion sisällä)

## v10.1

- Monen levyn asennusohjelmat: puuttuvia `.cab`-tiedostoja (Media-taulukon mukaan, esimerkiksi `Release.cab` ja `Common.cab` levyltä 2) etsitään vierestä, viereisistä kansioista ja arkiston sisältä, ja ne liitetään asennusohjelmaan automaattisesti; jos tiedosto puuttuu, loki kertoo suoraan, mikä tarvitaan ja millä levyllä se on
- ZIP-arkisto tai muu arkisto, jossa on useita levykansioita (`диск 1`, `диск 2`), käsitellään yhtenä tehtävänä: levypelin sisältävän arkiston asennusohjelmaa ei enää korvata levyn tiedostolla `Launcher.exe`

## v10.0

- Levypelien muunnos. Jos valitsit vanhan levypelin `.msi`-asennusohjelman, Portabilizer tekee nyt itse seuraavat:
- lukee sen taulukot (levyjen nimet `TRAOD1`/`TRAOD2`, rekisterimerkinnät, "levyltä"-kansiot);
- siirtää "levyltä"-tiedostot (esimerkiksi `Data\Audio`) pelikansioon kopioimatta niitä (tilaa ei mene hukkaan);
- luo tiedoston `Registry\<game>.reg`, jossa ovat asennusohjelman kirjoittamat asetukset (käyttäjän rekisteriin, ilman järjestelmänvalvojan oikeuksia), sekä tiedoston `keys.txt`, jotta pelin asetukset säilyvät;
- koostaa ensimmäisen levyn levykuvan `Discs\<label>.iso` asennusohjelman sisältävästä kansiosta (jos siinä on `Data`); Launch.bat liittää sen ennen käynnistystä ja irrottaa sen jälkeenpäin;
- tekee exe-tiedostoon todennetut yhteensopivuuspaikkaukset (tällä hetkellä: VMR9-video oletukseksi eräälle vanhalle moottorille, jota ilman peli kaatuu introssa Windows 10/11:ssä); alkuperäinen tallennetaan päätteellä `.bak`
- Jos asennusohjelmaa ei ole (valmis pelikansio), loki näyttää vihjeitä exe-tiedostosta: mitä rekisteriavaimia se lukee ja tarkistaako se levyn olemassaolon
- Korjattu: `{ROOT}` korvattiin `.reg`-tiedostossa yksinkertaisilla kenoviivoilla (`.reg` vaatii kaksinkertaiset); tallennetut asetukset ladataan nyt ennen varsinaisia `.reg`-tiedostoja, joten polut pysyvät oikeina kansion siirtämisen jälkeen
- Muistiinpanot levyjen muunnoksesta: `docs/AoD_notes.md`

## v9.4

- Vanhat levypelit: työkansio käynnistettäessä. Jos exe on kansiossa `bin` ja kansion `bin` vieressä on `data`, Launch.bat käynnistää pelin asennuksen juuresta (muuten se ei löydä tietojaan ja kaatuu latauksen aikana)
- Kansio `Discs` tiedoston Launch.bat vieressä: sen `*.iso`-levykuvat liitetään ennen käynnistystä ja irrotetaan ohjelmasta poistumisen jälkeen (kuten "Ota käyttöön" Resurssienhallinnassa, ilman järjestelmänvalvojan oikeuksia)
- Kansio `Registry` tiedoston Launch.bat vieressä: `*.reg`-tiedostot ladataan käyttäjän rekisteriin ennen käynnistystä (niissä `{ROOT}` korvataan siirrettävän kansion polulla); tiedoston `Registry\keys.txt` avaimet tallennetaan poistumisen jälkeen kansioon `Registry\saved` ja ladataan seuraavalla kerralla
- Tätä varten luodaan `Portable.ps1`; ilman kansioita `Discs` ja `Registry` Launch.bat toimii kuten ennenkin

## v9.3.5

- Pää-exe: InstallShieldin apuohjelmia (_ISDel.exe ja vastaavat) ei enää valita ohjelmaksi

## v9.3.4

- MSI: ennen purkamista tarkistetaan, mitä pakkaamattomia tiedostoja msi-tiedoston vierestä puuttuu (esimerkiksi kaikkia toisen levyn tiedostoja ei ole). Tällaiset tiedostot ohitetaan ja kaikki muu puretaan; ohitettujen tiedostojen luettelo kirjoitetaan lokiin

## v9.3.3

- MSI: DirectX9-komponentin tiedostot (levyn DirectX9-kansio) ohitetaan purettaessa, ilman niitä msiexec epäonnistui virheeseen 1309

## v9.3.2

- InstallScript-moottoria tarvitsevat MSI-paketit (isscript.msi, vaatii järjestelmänvalvojan oikeudet): purkamista ilman asennusta yritetään nyt uudelleen paketin väliaikaisella kopiolla ilman InstallScript-toimintoja. msiexec.log jää tuloskansioon

## v9.3.1

- Korjattu MSI:n purkaminen ilman asennusta: msiexec sai väärin muotoillun TARGETDIR-parametrin (polussa välilyöntejä) ja näytti ohjeen eikä tehnyt työtä

## v9.3

- Uusi välilehti "ISO-levykuva": koostaa levyn tiedostot sisältävästä kansiosta ISO-levykuvan halutulla taltion nimellä (esimerkiksi TRAOD1). Vanhoille peleille, jotka pyytävät asettamaan levyn: levykuva liitetään napsauttamalla hiiren oikealla "Ota käyttöön" (Windows 10 ja 11), se näkyy sen nimisenä DVD-asemana, ja peli näkee "levyn"
- Levykuva tehdään ilman kolmannen osapuolen ohjelmia (ISO 9660 ja Joliet: pitkät nimet ja Unicode, enintään 4 GB:n tiedostot)
- Käännetty kaikille 34 kielelle

## v9.2

- Pikakuvake työpöydälle: koostamisen jälkeen Portabilizer kysyy, luodaanko pikakuvake. Sen kaksoisnapsautus käynnistää ohjelman siirrettävästä kansiosta
- Pikakuvakkeen kuvake otetaan itse ohjelmasta; jos exe-tiedostossa ei ole kuvaketta, käytetään lähellä olevaa .ico-tiedostoa tai levyn autorun.inf-tiedoston kuvaketta
- Tuloskansiossa on Create_Shortcut.bat: jos kansio on siirretty, suorita se, niin pikakuvake luodaan uudelleen. "Historia"-välilehdellä on painike "Pikakuvake työpöydälle" jo koostetuille kansioille
- Korjattu: siirrettävien ohjelmien "Avaa"/"Tallenna"-ikkunat eivät enää näytä ilmoitusta "Location is not available". Launch.bat luo nyt kansioon Data kansiot Desktop, Downloads, Music, Pictures, Videos ja Saved Games (aiemmin niitä ei ollut, ja Windows avasi valintaikkunan juuri sinne). Jo koostetuille kansioille riittää luoda Launch.bat uudelleen tilalla "Vain Launch.bat" tai luoda nämä kansiot Data-kansioon käsin
- Käännetty kaikille 34 kielelle

## v9.1

- Käyttöliittymän kieli: "Kieli"-välilehti (maapallokuvakkeella), kuten Windowsin asetuksissa: jokainen kieli näkyy omalla nimellään ja sen alla on nimi käyttöliittymän kielellä. Ikkuna, vihjeet, loki, valintaikkunat ja historia on käännetty. Kielen vaihtaminen käynnistää ikkunan uudelleen; asetuksesi säilyvät
- Kielet: 34 (русский, English, Eesti, Français, Español, Deutsch, Italiano, Português, Nederlands, Polski, Українська, Svenska, Suomi, Türkçe, 中文, 日本語, 한국어, العربية, Čeština, Română, Magyar, Ελληνικά, עברית, हिन्दी, Indonesia, Tiếng Việt, ไทย, Български, Српски, Hrvatski, Latviešu, Lietuvių, Norsk, Dansk)
- Ensimmäisellä käynnistyskerralla käytetään Windowsin kieltä (jos se on käännetyistä), muuten englantia
- portabilizer.log-tiedosto kirjoitetaan edelleen venäjäksi, mikä helpottaa virheiden selvittämistä

## v9.0

- Kirjastoja ei tarvitse asentaa: ohjelma näkee, mitä peli tai sovellus tarvitsee, ja tarjoaa niiden asettamista exe-tiedoston viereen (tiedostot on sisäänrakennettu Portabilizeriin)
- DirectX: kesäkuu 2010 ja vanhemmat 2005-2009 julkaisut (d3dx9_24…43, d3dx10, XACT, XAudio, xinput) vanhoille peleille
- Visual C++ 2010, 2012, 2013 ja 2015-2022, OpenAL (yhdessä wrap_oal.dll:n kanssa)
- Cab-paketteja, joita ohjelma ei osaa lukea itse, ei enää ohiteta: purkamisen hoitaa expand.exe (Windows)
- Kirjastokokoelma rakennetaan tools/collect_redist.bat-skriptillä

## v8.9

- R-tila: tavallista exe-tiedostoa ei enää kopioida vaan se siirretään App-kansioon. Samalla asemalla tämä on välitön eikä vaadi lisätilaa (aiemmin työn aikana tarvittiin kaksinkertainen tila)
- Arkistoille ja asennusohjelmille R-tila vaatii edelleen tilaa: ne puretaan ensin ja vasta sitten lähde poistetaan. Voit purkaa toiselle asemalle "Kohde"-kentän avulla
- R-tilan vihje ja vahvistusikkuna on päivitetty
- Pikselikynäkuvakkeet (siniset tavalliselle versiolle, punaiset R:lle) "Klassinen (järjestelmän)" -teemassa; muissa teemoissa säilyvät pehmeät kuvakkeet

## v8.8

- Päivitysten tarkistus: ohjelma tarkistaa GitHub Releasesin itse ja kertoo, kun uusi versio on ilmestynyt (voidaan poistaa käytöstä "Versiot"-välilehden valintaruudulla)
- Toimii paremmin Portabilizer Launcherin kanssa: versiot luettelona, "uutta"-kuvaus, asennus yhdellä napsautuksella

## v8.7

- Teemat: vaalea, tumma, punaiset teemat R-tilalle, valitse oma värisi
- Asennetun 7-Zipin automaattinen haku
- DirectX-kirjastot ohjelman sisällä (valintaikkuna tulee näkyviin, jos pelistä ne puuttuvat)
- Käynnistys ilman UAC-kehotetta ohjelmille, jotka pyytävät järjestelmänvalvojan oikeuksia
- Poistettu kaksinkertainen muistivihje
