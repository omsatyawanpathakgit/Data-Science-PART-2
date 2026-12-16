# Laptop Price Predictor

A Flask website for the laptop price regression project. The form uses the 13 input features expected by the saved model, and its dropdown values are loaded from `cleaned_laptops.csv`.

## Run locally

From the project root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r api\requirements.txt
python api\app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Keep `LaptopPricePredictionModel.pkl` and `cleaned_laptops.csv` in the project root; the backend loads both from there.

The JSON API exposes `GET /api/options` and `POST /api/predict`. The estimate is produced by the project’s saved XGBoost pipeline and is not a guaranteed sale price.
