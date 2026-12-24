document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector(".contact-form");
  if (!form) return;
  form.addEventListener("submit", (event) => {
    const status = form.querySelector(".form-status");
    if (!form.checkValidity()) {
      event.preventDefault();
      form.reportValidity();
      if (status) status.textContent = "Please complete each field with a valid email address.";
      return;
    }
    if (status) status.textContent = "Sending your message…";
  });
});
