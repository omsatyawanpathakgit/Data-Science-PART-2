const form = document.querySelector("#predict-form");
const errorBox = document.querySelector("#form-error");
const submitButton = document.querySelector("#submit-button");
const resultPlaceholder = document.querySelector(".result-placeholder");
const resultContent = document.querySelector("#result-content");
const resultPrice = document.querySelector("#result-price");

function showError(message) {
  errorBox.textContent = message;
  errorBox.classList.remove("d-none");
}

async function loadOptions() {
  const response = await fetch("/api/app");
  if (!response.ok) {
    throw new Error("Could not load the supported laptop specifications.");
  }

  const options = await response.json();
  for (const [field, values] of Object.entries(options)) {
    if (field === "touchscreen" || field === "has_builtin_software") continue;
    const select = document.querySelector(`#${field}`);
    const preferredValue = select.dataset.default;

    for (const value of values) {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = field === "warranty_years"
        ? `${value} ${Number(value) === 1 ? "year" : "years"}`
        : field === "ram_gb"
          ? `${value} GB`
          : field === "ssd_gb"
            ? `${Number(value) >= 1024 ? Number(value) / 1024 + " TB" : value + " GB"}`
            : field === "display_inches"
              ? `${value} inches`
              : value;
      select.append(option);
    }

    if (values.some(value => String(value) === preferredValue)) {
      select.value = preferredValue;
    }
  }
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  errorBox.classList.add("d-none");
  submitButton.disabled = true;
  submitButton.querySelector("span").textContent = "Calculating estimate…";

  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());
  for (const field of ["processor_generation", "ram_gb", "ssd_gb", "display_inches", "warranty_years", "touchscreen", "has_builtin_software"]) {
    payload[field] = Number(payload[field]);
  }

  try {
    const response = await fetch("/api/app", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "The price estimate could not be calculated.");

    resultPlaceholder.classList.add("d-none");
    resultContent.classList.remove("d-none");
    resultPrice.textContent = new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: result.currency,
      maximumFractionDigits: 0
    }).format(result.predicted_price);
  } catch (error) {
    showError(error.message || "Unable to reach the prediction service. Please try again.");
  } finally {
    submitButton.disabled = false;
    submitButton.querySelector("span").textContent = "Estimate laptop price";
  }
});

loadOptions().catch(error => {
  showError(error.message || "Could not load the laptop options.");
  submitButton.disabled = true;
});
