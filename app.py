from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# ── Load model artifacts ──────────────────────────────────────────────────────
BASE = os.path.dirname(__file__)
BASE = os.path.dirname(__file__)

try:
    model = joblib.load(os.path.join(BASE, 'models', 'best_model.pkl'))
    scaler = joblib.load(os.path.join(BASE, 'models', 'scaler.pkl'))
    feature_columns = joblib.load(os.path.join(BASE, 'models', 'feature_columns.pkl'))
    MODEL_LOADED = True
except Exception as e:
    print(f"⚠️  Model not loaded: {e}")
    MODEL_LOADED = False


# ── Routes ────────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if not MODEL_LOADED:
        return jsonify({'error': 'Model not loaded. Run the notebook first.'}), 500

    try:
        data = request.get_json()

        longitude          = float(data['longitude'])
        latitude           = float(data['latitude'])
        housing_median_age = float(data['housing_median_age'])
        total_rooms        = float(data['total_rooms'])
        total_bedrooms     = float(data['total_bedrooms'])
        population         = float(data['population'])
        households         = float(data['households'])
        median_income      = float(data['median_income'])
        ocean_proximity    = data['ocean_proximity']

        # Feature engineering (must match notebook)
        rooms_per_household     = total_rooms    / max(households, 1)
        bedrooms_per_room       = total_bedrooms / max(total_rooms, 1)
        population_per_household = population   / max(households, 1)
        income_per_room         = median_income  / max(total_rooms, 1)

        row = {
            'longitude':                    longitude,
            'latitude':                     latitude,
            'housing_median_age':           housing_median_age,
            'total_rooms':                  total_rooms,
            'total_bedrooms':               total_bedrooms,
            'population':                   population,
            'households':                   households,
            'median_income':                median_income,
            'rooms_per_household':          rooms_per_household,
            'bedrooms_per_room':            bedrooms_per_room,
            'population_per_household':     population_per_household,
            'income_per_room':              income_per_room,
            'ocean_proximity_INLAND':       1 if ocean_proximity == 'INLAND'     else 0,
            'ocean_proximity_ISLAND':       1 if ocean_proximity == 'ISLAND'     else 0,
            'ocean_proximity_NEAR BAY':     1 if ocean_proximity == 'NEAR BAY'   else 0,
            'ocean_proximity_NEAR OCEAN':   1 if ocean_proximity == 'NEAR OCEAN' else 0,
        }

        # Align to training column order
        features = [row.get(col, 0) for col in feature_columns]
        features_scaled = scaler.transform([features])
        prediction = model.predict(features_scaled)[0]

        return jsonify({
            'prediction': round(float(prediction), 2),
            'formatted':  f"${float(prediction):,.0f}"
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
