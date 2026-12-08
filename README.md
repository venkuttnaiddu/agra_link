# Agro Link — Geo-Aware Direct Farmer to Consumer Supply Chain

A Flask web app connecting farmers directly to consumers. Farmers list crops
(Rice, Paddy, Jowar, Cotton, Dal, Wheat, Maize); consumers browse by crop and
click "Buy Now" to reveal the farmer's phone number so they can connect and
purchase directly — no middlemen.

## Features included
- Signup / Login (Farmer or Consumer account types), passwords hashed
- Home page: hero, feature highlights, crop category cards with live listing counts
- Geo Intelligence page: pick a state → district to see soil type, fertility index,
  NPK levels, organic carbon %, soil purity score, and top crops grown there
  (informational reference block)
- Farmer dashboard: add a crop listing (crop, area grown in acres, quantity,
  price/kg, organic yes/no, state/district) and manage (remove) listings
- Crop category pages: consumers see every farmer currently selling that crop
- Listing detail page: "Buy Now" reveals the farmer's phone number to connect directly
- Clean white, professional UI (no external UI framework needed)

## Project structure
```
agro_link/
  app.py                  # Flask app: models, routes, auth
  district_data.py        # Static geo/soil reference data (15 states, 111 districts) + crop list
  requirements.txt
  static/css/style.css    # All styling
  static/js/district-select.js   # State -> District dropdown loader (Register + Add Crop)
  templates/              # Jinja2 HTML templates
```

## Steps to run in VS Code

1. **Install prerequisites** (if not already installed)
   - Python 3.9+ from https://python.org (tick "Add to PATH" during install on Windows)
   - VS Code from https://code.visualstudio.com
   - In VS Code, install the "Python" extension (Microsoft) from the Extensions panel.

2. **Open the project folder**
   - In VS Code: `File → Open Folder…` → select the `agro_link` folder.

3. **Open a terminal in VS Code**
   - `Terminal → New Terminal` (or `` Ctrl+` ``).

4. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   ```
   Activate it:
   - Windows (PowerShell): `venv\Scripts\Activate.ps1`
   - Windows (cmd): `venv\Scripts\activate.bat`
   - macOS/Linux: `source venv/bin/activate`

   You should see `(venv)` appear at the start of your terminal prompt.
   In VS Code, also select this interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter" → choose the one inside `venv`.

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run the app**
   ```bash
   python app.py
   ```
   You should see:
   ```
   * Running on http://127.0.0.1:5000
   ```
   The database file `agro_link.db` (SQLite) is created automatically on first run,
   inside the `instance/` folder. (To keep existing data, copy your old `agro_link.db` into `instance/`.)

7. **Open it in your browser**
   Go to **http://127.0.0.1:5000**

8. **Try the full flow**
   - Click "Sign Up" → create a **Farmer** account (e.g. name, phone, password, pick Telangana/Warangal).
   - Log in → go to **Add Crop** → add e.g. Rice, 2 acres, 500 kg, ₹40/kg, organic checked.
   - Log out, sign up again as a **Consumer** account.
   - On the home page click the "Rice" category card → click "View & Buy" on the listing →
     click "Buy Now" → the farmer's phone number appears so you can contact them directly.
   - Visit "Geo Intelligence" in the nav bar and pick a state/district to see soil data.

## Adding more districts or states
Open `district_data.py` and add one line inside the right state, for example:
```python
"Visakhapatnam": _d(["Rice", "Maize", "Dal"], "Red Loamy Soil", 67, "N: Medium, P: Medium, K: Low", "0.52%", 76),
```
Arguments: top crops, soil type, fertility index (0-100), NPK levels, organic carbon, soil purity score (0-100).
To add a new state, add a new key to `STATE_DISTRICT_DATA`. All dropdowns update automatically.

**Important:** the soil values shipped here are illustrative demo data, not official survey readings.
Replace them with Soil Health Card / state agriculture department data before presenting them as real.

## Environment variables (optional)
- `SECRET_KEY` - session signing key (set this for any real deployment)
- `FLASK_DEBUG=0` - turn off debug mode

## Notes / next steps if you extend this for submission
- Swap the static `district_data.py` values for a real soil-survey dataset or API if available.
- Add a real map (e.g. Leaflet.js with OpenStreetMap tiles) on the Geo Intelligence page for the
  "interactive map integration" mentioned in your project description — the data layer is already
  structured (state → district → soil metrics) to plug straight into map markers.
- Add image uploads for crop listings using Flask's file upload handling if you want farmers
  to attach photos of their produce.
- For deployment (not just local demo), replace `app.run(debug=True)` with a production server
  such as `gunicorn` and disable debug mode.
