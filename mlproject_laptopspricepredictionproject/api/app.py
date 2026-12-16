from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory


PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_ROOT / "public"
MODEL_PATH = PROJECT_ROOT / "LaptopPricePredictionModel.pkl"
DATA_PATH = PROJECT_ROOT / "cleaned_laptops.csv"

FEATURES = [
    "brand",
    "processor_brand",
    "processor_family",
    "processor_generation",
    "ram_gb",
    "ram_type",
    "ssd_gb",
    "operating_system",
    "display_inches",
    "gpu",
    "warranty_years",
    "touchscreen",
    "has_builtin_software",
]
CATEGORICAL_FEATURES = {
    "brand",
    "processor_brand",
    "processor_family",
    "ram_type",
    "operating_system",
    "gpu",
}
NUMERIC_FEATURES = {
    "processor_generation",
    "ram_gb",
    "ssd_gb",
    "display_inches",
    "warranty_years",
}
BOOLEAN_FEATURES = {"touchscreen", "has_builtin_software"}


def load_options(dataset):
    options = {}
    for feature in FEATURES:
        values = dataset[feature].dropna()
        if feature in CATEGORICAL_FEATURES:
            options[feature] = sorted(values.astype(str).str.strip().unique().tolist())
        else:
            options[feature] = sorted(
                value.item() if hasattr(value, "item") else value
                for value in values.unique()
            )
    options["touchscreen"] = [0, 1]
    options["has_builtin_software"] = [0, 1]
    return options


def create_app():
    model = joblib.load(MODEL_PATH)
    dataset = pd.read_csv(DATA_PATH)
    options = load_options(dataset)
    app = Flask(__name__)

    @app.get("/")
    def index():
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.get("/<path:filename>")
    def frontend_file(filename):
        return send_from_directory(FRONTEND_DIR, filename)

    @app.get("/api/app")
    @app.get("/api/options")
    def get_options():
        return jsonify(options)

    @app.post("/api/app")
    @app.post("/api/predict")
    def predict():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify(error="Send the laptop details as a JSON object."), 400

        missing = [feature for feature in FEATURES if feature not in payload]
        if missing:
            return jsonify(error="Missing required fields: " + ", ".join(missing)), 400

        record = {}
        for feature in FEATURES:
            value = payload[feature]
            if feature in CATEGORICAL_FEATURES:
                if not isinstance(value, str) or value.strip() not in options[feature]:
                    return jsonify(error=f"Choose a valid {feature.replace('_', ' ')}."), 400
                record[feature] = value.strip()
            elif feature in BOOLEAN_FEATURES:
                if isinstance(value, bool):
                    value = int(value)
                if not isinstance(value, int) or value not in (0, 1):
                    return jsonify(error=f"{feature.replace('_', ' ')} must be yes or no."), 400
                record[feature] = value
            else:
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    return jsonify(error=f"{feature.replace('_', ' ')} must be a number."), 400
                if value not in options[feature]:
                    return jsonify(error=f"Choose a valid {feature.replace('_', ' ')}."), 400
                record[feature] = value

        input_frame = pd.DataFrame([record], columns=FEATURES)
        predicted_price = float(model.predict(input_frame)[0])
        return jsonify(predicted_price=round(predicted_price, 2), currency="INR")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
