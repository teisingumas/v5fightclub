/*
 * V5 svetainės registracijos formos prijungimas prie admin.v5.21pixels.lt
 * Įdėkite šį kodą į v5.21pixels.lt puslapį (prieš </body>) ir pakeiskite
 * FORM_SELECTOR bei laukų pavadinimus pagal savo formą.
 */
(function () {
  var API = 'https://admin.v5.21pixels.lt/api.php?a=register';
  var FORM_SELECTOR = '#registracija form'; // jūsų registracijos forma

  document.querySelectorAll(FORM_SELECTOR).forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = new FormData(form);
      var data = {
        type:    f.get('type')    || 'Grupinė treniruotė', // Treniruotės tipas
        group:   f.get('group')   || '',                    // Grupė
        trainer: f.get('trainer') || '',                    // Treneris
        name:    f.get('name')    || '',                    // Vardas, pavardė *
        age:     f.get('age')     || '',                    // Dalyvio amžius
        email:   f.get('email')   || '',                    // El. paštas *
        phone:   f.get('phone')   || '',                    // Telefonas *
        message: f.get('message') || '',                    // Žinutė
        website: f.get('website') || ''                     // paslėptas laukas nuo robotų (palikite tuščią)
      };
      var btn = form.querySelector('[type=submit]');
      if (btn) btn.disabled = true;
      fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (!j.ok) throw new Error(j.error || 'Nepavyko išsiųsti');
          form.reset();
          form.insertAdjacentHTML('beforeend', '<p class="form-ok">Ačiū! Registracija gauta – treneris susisieks el. paštu.</p>');
        })
        .catch(function (err) { alert(err.message + '. Bandykite dar kartą arba skambinkite treneriui.'); })
        .finally(function () { if (btn) btn.disabled = false; });
    });
  });
})();
