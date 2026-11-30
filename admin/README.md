# V5 Admin – salės valdymo programa

Adresas: **https://admin.v5.21pixels.lt**
Bandomasis prisijungimas: **admin / admin** (keičiamas faile `admin/config.php`).

## Kas yra programoje
- **Registracijos** – visos registracijos iš svetainės formos. Paieška pagal el. paštą, vardą ar telefoną. Būsenos „Nesusisiekta“ ir „Susisiekta“. Įrašus galima redaguoti, ištrinti ir paversti nariu. Jei kas nors registruojasi pakartotinai tuo pačiu el. paštu, atnaujinamas esamas įrašas (rodoma „×2“).
- **Nariai** – vardas, pavardė, telefonas, el. paštas, grupė, treneris, nuo kada sportuoja, pastabos, archyvas. Būsenos: Aktyvi / Baigiasi (≤5 d.) / Skola.
- **Mokėjimai** – sąrašas tų, kurie nesumokėjo arba kurių narystė greitai baigiasi. Mygtukas „Sumokėta“ pažymi mokėjimą vienu paspaudimu, o „Atšaukti“ jį atšaukia. Narystė galioja **1 kalendorinį mėnesį nuo mokėjimo datos** (sausio 31 d. → vasario 28 d.). Kiekvieną mokėjimą galima pakoreguoti (data, suma, galiojimas, pastaba) arba anuliuoti.
- **Istorija** – kiekvienas veiksmas: kas, kada, ką pakeitė (buvo → tapo), įskaitant prisijungimus ir nepavykusius bandymus prisijungti.
- Programą galima įdiegti telefone kaip PWA: Safari/Chrome → „Pridėti į pradžios ekraną“.

## Diegimas (Hostinger ar kitas PHP hostingas)
1. Hostinger hPanel → **Domenai → Subdomenai** → sukurkite `admin` domenui `v5.21pixels.lt`. Įsiminkite subdomeno aplanką, pvz. `public_html/admin`.
2. **Failų tvarkyklė** → įkelkite viso aplanko `admin/` **turinį** į tą subdomeno aplanką.
3. Įjunkite SSL subdomenui (hPanel → SSL).
4. Atidarykite https://admin.v5.21pixels.lt ir prisijunkite su admin/admin. Duomenų bazė (`data/v5.sqlite`) susikurs automatiškai su 1 bandoma registracija ir 1 bandomu nariu.

Reikalavimai: PHP 8.0 ar naujesnė versija su `pdo_sqlite` plėtiniu (Hostinger jį turi). Aplankas `data/` turi būti įrašomas.

## Svetainės formos prijungimas
Formai prijungti naudokite `svetaines-formos-prijungimas.js`: pakeiskite formos selektorių ir laukų pavadinimus pagal svetainės formą. Kodas siunčia registraciją į `api.php?a=register`. Leidžiami adresai (CORS) nurodyti `config.php` faile, `allowed_origins` sąraše.

## Saugumas prieš naudojant su tikrais duomenimis
- Pakeiskite `admin/admin` ir sukurkite atskirus 3 trenerių prisijungimus.
- `data/` aplankas ir `config.php` uždaryti per `.htaccess`.
- Darykite atsargines kopijas: užtenka nukopijuoti failą `data/v5.sqlite`.
