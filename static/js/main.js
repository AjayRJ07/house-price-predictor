const form       = document.getElementById('predict-form');
const btnText    = document.getElementById('btn-text');
const btnLoader  = document.getElementById('btn-loader');
const btn        = document.getElementById('predict-btn');
const resultCard = document.getElementById('result-card');
const resultVal  = document.getElementById('result-value');
const errorCard  = document.getElementById('error-card');
const errorMsg   = document.getElementById('error-msg');
const derivedGrid = document.getElementById('derived-grid');

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  // Reset UI
  resultCard.classList.remove('visible');
  errorCard.classList.add('hidden');
  btn.disabled = true;
  btnText.classList.add('hidden');
  btnLoader.classList.remove('hidden');

  // Collect form values
  const payload = {
    longitude:          parseFloat(document.getElementById('longitude').value),
    latitude:           parseFloat(document.getElementById('latitude').value),
    housing_median_age: parseFloat(document.getElementById('housing_median_age').value),
    total_rooms:        parseFloat(document.getElementById('total_rooms').value),
    total_bedrooms:     parseFloat(document.getElementById('total_bedrooms').value),
    population:         parseFloat(document.getElementById('population').value),
    households:         parseFloat(document.getElementById('households').value),
    median_income:      parseFloat(document.getElementById('median_income').value),
    ocean_proximity:    document.getElementById('ocean_proximity').value,
  };

  try {
    const res  = await fetch('/predict', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload),
    });
    const data = await res.json();

    if (data.error) {
      showError(data.error);
    } else {
      showResult(data.formatted, payload);
    }
  } catch (err) {
    showError('Could not connect to server. Make sure Flask is running.');
  } finally {
    btn.disabled = false;
    btnText.classList.remove('hidden');
    btnLoader.classList.add('hidden');
  }
});

function showResult(formatted, p) {
  resultVal.textContent = formatted;

  // Derived feature cards
  const derived = [
    { label: 'Rooms / Household',      value: (p.total_rooms    / Math.max(p.households, 1)).toFixed(2) },
    { label: 'Bedrooms / Room',        value: (p.total_bedrooms / Math.max(p.total_rooms, 1)).toFixed(3) },
    { label: 'Population / Household', value: (p.population     / Math.max(p.households, 1)).toFixed(2) },
    { label: 'Income / Room',          value: (p.median_income  / Math.max(p.total_rooms, 1)).toFixed(5) },
  ];

  derivedGrid.innerHTML = derived.map(d => `
    <div class="derived-item">
      <div class="d-label">${d.label}</div>
      <div class="d-value">${d.value}</div>
    </div>
  `).join('');

  resultCard.classList.add('visible');
  resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorCard.classList.remove('hidden');
  errorCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
}
