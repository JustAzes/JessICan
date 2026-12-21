(() => {
  'use strict';

  const form = document.forms.contact;
  if (!form || !window.fetch) return;

  const fields = form.querySelector('fieldset');
  const status = document.getElementById('contact-status');
  const params = new URLSearchParams(location.search);
  if (params.has('betreff')) form.elements.betreff.value = params.get('betreff');
  if (params.has('nachricht')) form.elements.message.value = params.get('nachricht');

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (fields.disabled) return;

    const data = new FormData(form);
    fields.disabled = true;
    status.textContent = 'Ihre Nachricht wird gesendet …';

    try {
      // Keine Formspree-Seite öffnen, keine Cookies senden oder annehmen.
      const response = await fetch(form.action, {
        method: 'POST',
        body: data,
        headers: { Accept: 'application/json' },
        credentials: 'omit',
        redirect: 'error',
        referrerPolicy: 'no-referrer',
        signal: window.AbortSignal?.timeout?.(30000),
      });
      if (!response.ok || !(await response.json()).ok) throw new Error();
      form.reset();
      status.textContent = 'Vielen Dank! Ihre Nachricht wurde gesendet.';
    } catch {
      status.textContent = 'Der Versand konnte nicht bestätigt werden. Ihre Eingaben sind noch da. Sie erreichen mich auch per Telefon oder E-Mail.';
    } finally {
      fields.disabled = false;
    }
  });

  document.getElementById('sendMessageButton').disabled = false;
  document.getElementById('contact-fallback').hidden = true;
  form.hidden = false;
})();
