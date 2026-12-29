// Each preview has one text field. Wait for a submission before showing a correction.
function previewForm(form, describe, check) {
  const field = form.querySelector('.s-field');
  const hint = field.getAttribute('aria-describedby');
  const error = form.querySelector('.s-error');
  const result = form.querySelector('[role="status"]');

  function showError(message) {
    error.hidden = !message;
    if (message) {
      const text = error.querySelector('p');
      if (text.textContent !== message) text.textContent = message;
      field.setAttribute('aria-invalid', 'true');
    } else {
      field.removeAttribute('aria-invalid');
    }
    const description = [hint, message && error.id].filter(Boolean).join(' ');
    if (description) field.setAttribute('aria-describedby', description);
    else field.removeAttribute('aria-describedby');
  }

  form.oninput = () => {
    result.textContent = '';
    if (!error.hidden) showError(check(field));
  };
  form.onsubmit = event => {
    event.preventDefault();
    result.textContent = '';
    const message = check(field);
    showError(message);
    if (message) return field.focus();
    result.replaceChildren(describe(new FormData(form)));
    result.scrollIntoView({ block: 'nearest' });
  };
}
