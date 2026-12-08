# district_data.py
# Static "Geo-Aware Intelligence" reference data.
#
# NOTE: The soil metrics below are ILLUSTRATIVE, approximate values meant to power
# the demo UI (soil type, fertility index, NPK class, organic carbon, purity score).
# They are NOT official survey readings. For production, replace them with data from
# the Soil Health Card portal / state agriculture department / a GIS API.
#
# To add a district, add one line using _d(...) inside the right state.
# To add a state, add a new key to STATE_DISTRICT_DATA.


def _d(top_crops, soil_type, fertility_index, npk, organic_carbon, soil_purity_score):
    """Build one district record (keeps the table below compact and consistent)."""
    return {
        "top_crops": top_crops,
        "soil_type": soil_type,
        "fertility_index": fertility_index,
        "npk": npk,
        "organic_carbon": organic_carbon,
        "soil_purity_score": soil_purity_score,
    }


STATE_DISTRICT_DATA = {
    # ------------------------------------------------------------------ Telangana
    "Telangana": {
        "Warangal":     _d(["Rice", "Cotton", "Maize"], "Black Cotton Soil", 78, "N: Medium, P: High, K: Medium", "0.62%", 84),
        "Nizamabad":    _d(["Rice", "Jowar", "Turmeric"], "Red Loamy Soil", 71, "N: Low, P: Medium, K: High", "0.55%", 79),
        "Karimnagar":   _d(["Paddy", "Rice", "Dal"], "Alluvial Soil", 74, "N: Medium, P: Medium, K: Medium", "0.58%", 81),
        "Adilabad":     _d(["Cotton", "Jowar", "Dal"], "Black Cotton Soil", 68, "N: Low, P: Medium, K: High", "0.50%", 75),
        "Khammam":      _d(["Rice", "Cotton", "Maize"], "Red Sandy Loam", 72, "N: Medium, P: Medium, K: Medium", "0.57%", 80),
        "Nalgonda":     _d(["Paddy", "Cotton", "Dal"], "Red Sandy Soil", 65, "N: Low, P: Medium, K: Medium", "0.46%", 72),
        "Medak":        _d(["Maize", "Jowar", "Dal"], "Red Chalka Soil", 64, "N: Low, P: Low, K: Medium", "0.44%", 71),
        "Mahabubnagar": _d(["Rice", "Jowar", "Dal"], "Red Sandy Loam", 62, "N: Low, P: Low, K: Medium", "0.42%", 70),
        "Rangareddy":   _d(["Maize", "Dal", "Jowar"], "Red Loamy Soil", 66, "N: Medium, P: Low, K: Medium", "0.48%", 73),
    },
    # ------------------------------------------------------------- Andhra Pradesh
    "Andhra Pradesh": {
        "Guntur":         _d(["Cotton", "Dal", "Jowar"], "Black Soil", 69, "N: Medium, P: Low, K: High", "0.48%", 76),
        "Krishna":        _d(["Rice", "Paddy"], "Deltaic Alluvium", 82, "N: High, P: High, K: Medium", "0.71%", 88),
        "East Godavari":  _d(["Paddy", "Rice", "Maize"], "Deltaic Alluvium", 84, "N: High, P: High, K: Medium", "0.74%", 89),
        "West Godavari":  _d(["Paddy", "Rice", "Maize"], "Deltaic Alluvium", 83, "N: High, P: Medium, K: Medium", "0.72%", 88),
        "Visakhapatnam":  _d(["Rice", "Maize", "Dal"], "Red Loamy Soil", 67, "N: Medium, P: Medium, K: Low", "0.52%", 76),
        "Srikakulam":     _d(["Paddy", "Rice", "Dal"], "Red Sandy Loam", 68, "N: Medium, P: Medium, K: Medium", "0.54%", 77),
        "Vizianagaram":   _d(["Paddy", "Maize", "Dal"], "Red Loamy Soil", 66, "N: Medium, P: Low, K: Medium", "0.50%", 75),
        "Prakasam":       _d(["Cotton", "Dal", "Jowar"], "Black Cotton Soil", 63, "N: Low, P: Medium, K: High", "0.45%", 72),
        "Nellore":        _d(["Paddy", "Rice"], "Alluvial and Coastal Sand", 73, "N: Medium, P: Medium, K: Medium", "0.56%", 80),
        "Kurnool":        _d(["Cotton", "Jowar", "Dal"], "Black Cotton Soil", 64, "N: Low, P: Medium, K: High", "0.43%", 71),
        "Anantapur":      _d(["Jowar", "Dal", "Maize"], "Red Sandy Soil", 58, "N: Low, P: Low, K: Medium", "0.36%", 66),
        "Chittoor":       _d(["Rice", "Maize", "Dal"], "Red Loamy Soil", 65, "N: Medium, P: Low, K: Medium", "0.49%", 73),
        "Kadapa":         _d(["Cotton", "Jowar", "Dal"], "Red and Black Mixed Soil", 62, "N: Low, P: Medium, K: Medium", "0.42%", 70),
    },
    # --------------------------------------------------------------------- Punjab
    "Punjab": {
        "Ludhiana":   _d(["Wheat", "Rice"], "Alluvial Soil", 85, "N: High, P: Medium, K: High", "0.65%", 90),
        "Amritsar":   _d(["Wheat", "Maize"], "Alluvial Soil", 80, "N: High, P: Medium, K: Medium", "0.60%", 85),
        "Patiala":    _d(["Wheat", "Rice", "Maize"], "Alluvial Loam", 84, "N: High, P: Medium, K: High", "0.64%", 89),
        "Jalandhar":  _d(["Wheat", "Rice", "Maize"], "Alluvial Loam", 83, "N: High, P: Medium, K: Medium", "0.62%", 88),
        "Bathinda":   _d(["Cotton", "Wheat", "Rice"], "Sandy Loam", 70, "N: Medium, P: Medium, K: High", "0.45%", 76),
        "Sangrur":    _d(["Wheat", "Rice"], "Alluvial Soil", 82, "N: High, P: Medium, K: High", "0.61%", 87),
        "Ferozepur":  _d(["Wheat", "Cotton", "Rice"], "Sandy Loam", 72, "N: Medium, P: Medium, K: High", "0.50%", 79),
    },
    # ---------------------------------------------------------------- Maharashtra
    "Maharashtra": {
        "Nagpur":      _d(["Cotton", "Jowar", "Dal"], "Regur (Black) Soil", 66, "N: Low, P: Medium, K: High", "0.45%", 73),
        "Pune":        _d(["Jowar", "Maize", "Dal"], "Red-Black Mixed Soil", 70, "N: Medium, P: Medium, K: Medium", "0.52%", 77),
        "Nashik":      _d(["Maize", "Jowar", "Wheat"], "Black Soil", 71, "N: Medium, P: Medium, K: High", "0.54%", 78),
        "Aurangabad":  _d(["Cotton", "Jowar", "Maize"], "Black Cotton Soil", 64, "N: Low, P: Medium, K: High", "0.44%", 72),
        "Kolhapur":    _d(["Rice", "Jowar", "Maize"], "Red Laterite and Black Soil", 76, "N: Medium, P: Medium, K: Medium", "0.66%", 82),
        "Solapur":     _d(["Jowar", "Dal", "Cotton"], "Medium Black Soil", 60, "N: Low, P: Medium, K: High", "0.40%", 69),
        "Amravati":    _d(["Cotton", "Dal", "Jowar"], "Regur (Black) Soil", 67, "N: Low, P: Medium, K: High", "0.47%", 74),
        "Latur":       _d(["Dal", "Jowar", "Maize"], "Medium to Deep Black Soil", 65, "N: Low, P: Medium, K: High", "0.46%", 73),
    },
    # ------------------------------------------------------------------ Karnataka
    "Karnataka": {
        "Mandya":      _d(["Paddy", "Rice", "Maize"], "Red Loamy Soil", 75, "N: Medium, P: Medium, K: Medium", "0.60%", 82),
        "Raichur":     _d(["Paddy", "Cotton", "Jowar"], "Black Cotton Soil", 70, "N: Medium, P: Medium, K: High", "0.50%", 77),
        "Belgaum":     _d(["Maize", "Jowar", "Dal"], "Medium Black Soil", 72, "N: Medium, P: Medium, K: High", "0.55%", 79),
        "Dharwad":     _d(["Cotton", "Jowar", "Maize"], "Black Soil", 71, "N: Medium, P: Medium, K: High", "0.53%", 78),
        "Davanagere":  _d(["Maize", "Rice", "Jowar"], "Red and Black Mixed Soil", 69, "N: Medium, P: Low, K: Medium", "0.49%", 76),
        "Bellary":     _d(["Jowar", "Cotton", "Maize"], "Black and Red Soil", 66, "N: Low, P: Medium, K: High", "0.44%", 73),
        "Gulbarga":    _d(["Dal", "Jowar", "Cotton"], "Deep Black Soil", 68, "N: Low, P: Medium, K: High", "0.46%", 75),
        "Shimoga":     _d(["Rice", "Maize"], "Lateritic and Red Soil", 73, "N: Medium, P: Low, K: Medium", "0.70%", 81),
    },
    # ----------------------------------------------------------------- Tamil Nadu
    "Tamil Nadu": {
        "Thanjavur":    _d(["Paddy", "Rice", "Dal"], "Deltaic Alluvium", 86, "N: High, P: High, K: Medium", "0.75%", 90),
        "Tiruvarur":    _d(["Paddy", "Rice", "Dal"], "Deltaic Alluvium", 84, "N: High, P: Medium, K: Medium", "0.72%", 88),
        "Madurai":      _d(["Rice", "Cotton", "Dal"], "Red and Black Soil", 68, "N: Medium, P: Medium, K: Medium", "0.50%", 76),
        "Coimbatore":   _d(["Cotton", "Maize", "Jowar"], "Red Loamy and Black Soil", 70, "N: Medium, P: Medium, K: High", "0.54%", 78),
        "Salem":        _d(["Maize", "Jowar", "Dal"], "Red Loamy Soil", 66, "N: Low, P: Medium, K: Medium", "0.47%", 74),
        "Erode":        _d(["Rice", "Maize", "Cotton"], "Red Sandy Loam", 69, "N: Medium, P: Medium, K: Medium", "0.51%", 77),
        "Tirunelveli":  _d(["Paddy", "Cotton", "Dal"], "Black and Red Soil", 71, "N: Medium, P: Medium, K: Medium", "0.55%", 78),
        "Villupuram":   _d(["Paddy", "Maize", "Dal"], "Red Sandy Loam", 64, "N: Low, P: Medium, K: Medium", "0.43%", 72),
    },
    # -------------------------------------------------------------- Uttar Pradesh
    "Uttar Pradesh": {
        "Meerut":       _d(["Wheat", "Rice", "Maize"], "Alluvial Soil", 84, "N: High, P: Medium, K: High", "0.63%", 88),
        "Lucknow":      _d(["Wheat", "Rice", "Dal"], "Alluvial Loam", 80, "N: Medium, P: Medium, K: High", "0.58%", 84),
        "Varanasi":     _d(["Wheat", "Rice", "Dal"], "Alluvial Soil", 78, "N: Medium, P: Medium, K: Medium", "0.56%", 82),
        "Agra":         _d(["Wheat", "Maize", "Jowar"], "Alluvial Sandy Loam", 72, "N: Medium, P: Low, K: Medium", "0.46%", 77),
        "Gorakhpur":    _d(["Rice", "Wheat", "Maize"], "Alluvial Soil", 79, "N: Medium, P: Medium, K: Medium", "0.57%", 83),
        "Kanpur":       _d(["Wheat", "Dal", "Rice"], "Alluvial Loam", 76, "N: Medium, P: Medium, K: Medium", "0.52%", 80),
        "Bareilly":     _d(["Wheat", "Rice", "Maize"], "Alluvial Soil", 81, "N: High, P: Medium, K: Medium", "0.60%", 85),
        "Allahabad":    _d(["Wheat", "Rice", "Dal"], "Alluvial Soil", 75, "N: Medium, P: Medium, K: Medium", "0.51%", 80),
    },
    # -------------------------------------------------------------------- Haryana
    "Haryana": {
        "Karnal":      _d(["Wheat", "Rice"], "Alluvial Soil", 85, "N: High, P: Medium, K: High", "0.64%", 90),
        "Kurukshetra": _d(["Rice", "Wheat"], "Alluvial Soil", 84, "N: High, P: Medium, K: High", "0.62%", 89),
        "Hisar":       _d(["Wheat", "Cotton", "Dal"], "Sandy Loam", 72, "N: Medium, P: Medium, K: High", "0.46%", 78),
        "Sirsa":       _d(["Cotton", "Wheat", "Rice"], "Sandy Loam", 70, "N: Medium, P: Medium, K: High", "0.44%", 76),
        "Rohtak":      _d(["Wheat", "Rice", "Maize"], "Alluvial Loam", 78, "N: Medium, P: Medium, K: Medium", "0.54%", 83),
        "Ambala":      _d(["Wheat", "Rice", "Maize"], "Alluvial Soil", 82, "N: High, P: Medium, K: Medium", "0.61%", 86),
    },
    # ------------------------------------------------------------- Madhya Pradesh
    "Madhya Pradesh": {
        "Indore":       _d(["Wheat", "Dal", "Maize"], "Medium to Deep Black Soil", 73, "N: Medium, P: Medium, K: High", "0.56%", 79),
        "Bhopal":       _d(["Wheat", "Dal", "Maize"], "Deep Black Soil", 74, "N: Medium, P: Medium, K: High", "0.58%", 80),
        "Jabalpur":     _d(["Wheat", "Rice", "Dal"], "Mixed Red and Black Soil", 70, "N: Medium, P: Low, K: Medium", "0.52%", 77),
        "Gwalior":      _d(["Wheat", "Jowar", "Dal"], "Alluvial and Sandy Loam", 66, "N: Low, P: Medium, K: Medium", "0.44%", 73),
        "Ujjain":       _d(["Wheat", "Dal", "Cotton"], "Deep Black Soil", 72, "N: Medium, P: Medium, K: High", "0.55%", 78),
        "Hoshangabad":  _d(["Wheat", "Dal", "Rice"], "Deep Black Soil", 77, "N: Medium, P: High, K: High", "0.62%", 84),
        "Sagar":        _d(["Wheat", "Dal", "Jowar"], "Black and Mixed Soil", 67, "N: Low, P: Medium, K: Medium", "0.48%", 74),
    },
    # -------------------------------------------------------------------- Gujarat
    "Gujarat": {
        "Rajkot":        _d(["Cotton", "Dal", "Wheat"], "Medium Black Soil", 66, "N: Low, P: Medium, K: High", "0.44%", 73),
        "Ahmedabad":     _d(["Cotton", "Wheat", "Jowar"], "Alluvial Sandy Loam", 67, "N: Medium, P: Medium, K: Medium", "0.45%", 74),
        "Surat":         _d(["Rice", "Cotton", "Dal"], "Deep Black Soil", 74, "N: Medium, P: Medium, K: High", "0.58%", 80),
        "Vadodara":      _d(["Cotton", "Maize", "Dal"], "Black and Alluvial Soil", 72, "N: Medium, P: Medium, K: High", "0.54%", 78),
        "Junagadh":      _d(["Cotton", "Dal", "Wheat"], "Medium Black Soil", 68, "N: Low, P: Medium, K: High", "0.47%", 75),
        "Banaskantha":   _d(["Jowar", "Wheat", "Maize"], "Sandy Soil", 58, "N: Low, P: Low, K: Medium", "0.34%", 66),
        "Bhavnagar":     _d(["Cotton", "Jowar", "Wheat"], "Medium Black Soil", 65, "N: Low, P: Medium, K: High", "0.43%", 72),
    },
    # ----------------------------------------------------------------- West Bengal
    "West Bengal": {
        "Burdwan":           _d(["Paddy", "Rice", "Dal"], "Alluvial Soil", 86, "N: High, P: High, K: Medium", "0.76%", 91),
        "Hooghly":           _d(["Paddy", "Rice", "Maize"], "Alluvial Soil", 84, "N: High, P: Medium, K: Medium", "0.72%", 89),
        "Midnapore":         _d(["Paddy", "Rice", "Dal"], "Lateritic and Alluvial Soil", 73, "N: Medium, P: Low, K: Medium", "0.60%", 80),
        "Nadia":             _d(["Paddy", "Rice", "Wheat"], "Alluvial Soil", 83, "N: High, P: Medium, K: High", "0.70%", 88),
        "Murshidabad":       _d(["Paddy", "Rice", "Maize"], "Alluvial Soil", 82, "N: High, P: Medium, K: Medium", "0.68%", 87),
        "Jalpaiguri":        _d(["Rice", "Paddy", "Maize"], "Sandy and Acidic Soil", 70, "N: Medium, P: Low, K: Medium", "0.78%", 78),
        "North 24 Parganas": _d(["Paddy", "Rice", "Dal"], "Alluvial Soil", 81, "N: High, P: Medium, K: Medium", "0.66%", 86),
    },
    # --------------------------------------------------------------------- Odisha
    "Odisha": {
        "Cuttack":    _d(["Paddy", "Rice", "Dal"], "Deltaic Alluvium", 80, "N: Medium, P: Medium, K: Medium", "0.65%", 85),
        "Puri":       _d(["Paddy", "Rice"], "Coastal Alluvium", 76, "N: Medium, P: Low, K: Medium", "0.58%", 81),
        "Ganjam":     _d(["Paddy", "Rice", "Maize"], "Red and Alluvial Soil", 72, "N: Medium, P: Medium, K: Medium", "0.54%", 78),
        "Sambalpur":  _d(["Paddy", "Rice", "Dal"], "Red and Yellow Soil", 68, "N: Medium, P: Low, K: Medium", "0.52%", 75),
        "Balasore":   _d(["Paddy", "Rice", "Maize"], "Alluvial and Lateritic Soil", 74, "N: Medium, P: Medium, K: Medium", "0.56%", 79),
        "Koraput":    _d(["Paddy", "Maize", "Dal"], "Red Lateritic Soil", 62, "N: Low, P: Low, K: Medium", "0.60%", 71),
    },
    # ---------------------------------------------------------------------- Bihar
    "Bihar": {
        "Patna":       _d(["Wheat", "Rice", "Dal"], "Alluvial Soil", 80, "N: Medium, P: Medium, K: High", "0.58%", 84),
        "Gaya":        _d(["Paddy", "Wheat", "Dal"], "Alluvial and Sandy Loam", 72, "N: Medium, P: Low, K: Medium", "0.48%", 77),
        "Bhagalpur":   _d(["Rice", "Maize", "Wheat"], "Alluvial Soil", 78, "N: Medium, P: Medium, K: Medium", "0.55%", 82),
        "Muzaffarpur": _d(["Rice", "Wheat", "Maize"], "Alluvial Soil", 82, "N: High, P: Medium, K: Medium", "0.62%", 86),
        "Darbhanga":   _d(["Paddy", "Wheat", "Maize"], "Alluvial Soil", 81, "N: Medium, P: Medium, K: Medium", "0.60%", 85),
        "Purnia":      _d(["Rice", "Maize", "Wheat"], "Alluvial Soil", 77, "N: Medium, P: Low, K: Medium", "0.54%", 81),
    },
    # ------------------------------------------------------------------ Rajasthan
    "Rajasthan": {
        "Jaipur":      _d(["Wheat", "Jowar", "Dal"], "Sandy Loam", 62, "N: Low, P: Medium, K: Medium", "0.38%", 70),
        "Kota":        _d(["Wheat", "Dal", "Maize"], "Medium Black Soil", 74, "N: Medium, P: Medium, K: High", "0.56%", 80),
        "Alwar":       _d(["Wheat", "Jowar", "Dal"], "Sandy Loam", 64, "N: Low, P: Medium, K: Medium", "0.40%", 72),
        "Sri Ganganagar": _d(["Wheat", "Cotton", "Rice"], "Alluvial Sandy Loam", 76, "N: Medium, P: Medium, K: High", "0.50%", 81),
        "Bharatpur":   _d(["Wheat", "Dal", "Jowar"], "Alluvial Loam", 70, "N: Medium, P: Medium, K: Medium", "0.46%", 76),
        "Udaipur":     _d(["Maize", "Wheat", "Dal"], "Red Loamy Soil", 66, "N: Medium, P: Low, K: Medium", "0.50%", 74),
    },
    # --------------------------------------------------------------- Chhattisgarh
    "Chhattisgarh": {
        "Raipur":       _d(["Paddy", "Rice", "Dal"], "Red and Yellow Soil", 72, "N: Medium, P: Low, K: Medium", "0.55%", 79),
        "Durg":         _d(["Paddy", "Rice", "Dal"], "Red and Yellow Soil", 71, "N: Medium, P: Low, K: Medium", "0.54%", 78),
        "Bilaspur":     _d(["Paddy", "Rice", "Maize"], "Red and Yellow Soil", 70, "N: Medium, P: Low, K: Medium", "0.52%", 77),
        "Rajnandgaon":  _d(["Paddy", "Rice", "Dal"], "Red and Yellow Soil", 69, "N: Medium, P: Low, K: Medium", "0.51%", 76),
        "Bastar":       _d(["Paddy", "Maize", "Dal"], "Red Lateritic Soil", 63, "N: Low, P: Low, K: Medium", "0.58%", 72),
    },
}

# Crops supported by the marketplace (used for dashboard dropdowns and home page categories)
CROP_LIST = ["Rice", "Paddy", "Jowar", "Cotton", "Dal", "Wheat", "Maize"]


def get_states():
    return sorted(STATE_DISTRICT_DATA.keys())


def get_districts(state):
    return sorted(STATE_DISTRICT_DATA.get(state, {}).keys())


def get_district_info(state, district):
    return STATE_DISTRICT_DATA.get(state, {}).get(district)


def is_valid_location(state, district):
    """True if `district` exists under `state` in the reference data."""
    return district in STATE_DISTRICT_DATA.get(state, {})
