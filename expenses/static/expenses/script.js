// Ask before deleting
document.querySelectorAll(".delete").forEach((form) => {
  form.addEventListener("submit", (event) => {
    if (!confirm("Delete this expense?")) event.preventDefault();
  });
});

// Apply the category filter as soon as it changes
const filter = document.getElementById("filter");
filter.addEventListener("change", () => filter.form.submit());