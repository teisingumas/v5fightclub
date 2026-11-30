<?php
// V5 Fight Club – valdymo programos nustatymai.
// SVARBU: admin/admin yra tik bandomasis prisijungimas. Prieš naudojant tikrus duomenis pakeiskite.

return [
    // Bandomasis prisijungimas (vienas vartotojas)
    'users' => [
        'admin' => ['password' => 'admin', 'name' => 'Admin', 'role' => 'admin'],
    ],

    // SQLite duomenų bazės failas (aplankas data/ uždarytas per .htaccess)
    'db_path' => __DIR__ . '/data/v5.sqlite',

    'timezone' => 'Europe/Vilnius',

    // Iš kurių svetainių leidžiama siųsti registracijos formą (CORS)
    'allowed_origins' => [
        'https://v5.21pixels.lt',
        'https://v5fightclub.lt',
        'https://www.v5fightclub.lt',
    ],

    // Numatytosios kainos (iš svetainės „Kainos“ skilties)
    'default_amount' => 100,
    'single_amount' => 15,

    // Kiek dienų iki pabaigos rodyti „Baigiasi“
    'expiring_days' => 5,

    'trainers' => ['Vitas Karosas', 'Ričardas Kulis', 'Rolandas Sriubiškis'],

    'groups' => [
        'Rytinis kikboksas – Ričardas · Pr, Tr 08:30',
        'Rytinis kikboksas – Rolandas · An, Kt 08:30',
        'Jaunimas (13–17 m.) · Pr, Tr 17:00',
        'Vaikai (6–12 m.) · An, Kt 17:00',
        'Kikboksas – Vitas ir Ričardas · Pr, Tr 18:15',
        'Kikboksas – Rolandas · An, Kt 18:15',
        'Muay Thai – Vitas Karosas · Pr, Tr 19:15',
        'Kikboksas · An, Kt 19:15',
        'Privati treniruotė',
        'Vienkartinis apsilankymas',
    ],
];
