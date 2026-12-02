from flask import Flask,render_template,request
import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, 'frontend')
)

MODEL_PATH = os.path.join(BASE_DIR,'movie_review_sentimentPredictor.pkl')
VECTORIZER_PATH = os.path.join(BASE_DIR, 'tfidf_vectorizer.pkl')

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)

@app.route("/",methods=["GET","POST"])
def index():
    prediction = None
    review = None
    
    if request.method == "POST":
        review = request.form.get("review")
        review_vectorized = vectorizer.transform([review])
        prediction = model.predict(review_vectorized)[0]

        if prediction == 1:
            prediction = "Positive Review"
        else:
            prediction = "Negative Review"

    return render_template("index.html",prediction=prediction,review=review)

if __name__ == "__main__":
    app.run(debug=True)