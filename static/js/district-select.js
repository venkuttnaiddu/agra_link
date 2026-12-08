// Fills the #district <select> based on the chosen #state, using /api/districts.
// Used by the Register and Add Crop pages.
async function loadDistricts() {
  const stateSelect = document.getElementById('state');
  const districtSelect = document.getElementById('district');
  const optional = districtSelect.dataset.optional === 'true';
  const emptyLabel = optional ? '-- Select District (optional) --' : '-- Select District --';
  const state = stateSelect.value;

  if (!state) {
    districtSelect.innerHTML = '<option value="">-- Select State First --</option>';
    return;
  }

  districtSelect.innerHTML = '<option value="">Loading...</option>';
  try {
    const res = await fetch('/api/districts?state=' + encodeURIComponent(state));
    if (!res.ok) throw new Error('Request failed');
    const data = await res.json();
    districtSelect.innerHTML = '<option value="">' + emptyLabel + '</option>';
    data.districts.forEach(function (d) {
      const opt = document.createElement('option');
      opt.value = d;
      opt.textContent = d;
      districtSelect.appendChild(opt);
    });
  } catch (e) {
    districtSelect.innerHTML = '<option value="">-- Could not load districts --</option>';
  }
}
