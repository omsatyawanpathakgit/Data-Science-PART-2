
# Data Science & Machine Learning Projects — Part 2

A collective portfolio of end-to-end Data Science and Machine Learning projects by **Om Satyawan Pathak**.

This repository brings together five projects covering supervised learning, unsupervised learning, regression, and Natural Language Processing (NLP).

The projects were developed using Python, with data cleaning, exploratory data analysis (EDA), feature engineering, model training, evaluation, and model export. The interactive applications are deployed on **Vercel**.

---

## Table of Contents

- [Portfolio Overview](#https://ospprofilewebsite.vercel.app/)
- [Projects](#projects)
  - [1. Customer Churn Prediction](#https://customerchurnprediction-liart.vercel.app/)
  - [2. Customer Segmentation](#https://customersegmentationprediction.vercel.app/)
  - [3. E-commerce Sales Prediction](#https://ecommerce-sales-prediction.vercel.app/)
  - [4. IMDb Sentiment Analysis](#https://imdbmoviereviewssentimentpredictor.vercel.app/)
  - [5. Laptop Price Prediction](#https://laptop-price-prediction-project.vercel.app/)
- [Technology Stack](#technology-stack)
- [Machine Learning Workflow](#general-machine-learning-workflow)
- [Running Locally](#running-the-projects-locally)
- [Deployment](#deployment)
- [Repository Structure](#suggested-repository-structure)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Portfolio Overview

| # | Project | ML Category | Main Algorithm |
|---|---|---|---|
| 1 | Customer Churn Prediction | Classification | Logistic Regression |
| 2 | Customer Segmentation | Clustering | K-Means |
| 3 | E-commerce Sales Prediction | Regression | XGBoost Regressor |
| 4 | IMDb Sentiment Analysis | NLP / Classification | Logistic Regression |
| 5 | Laptop Price Prediction | Regression | XGBoost Regressor |

---

## Live Project Links

All projects are deployed on Vercel.

| Project | Live Demo |
|---|---|
| Customer Churn Prediction | https://customerchurnprediction-liart.vercel.app/ |
| Customer Segmentation | https://customersegmentationprediction.vercel.app/ |
| E-commerce Sales Prediction | https://ecommerce-sales-prediction.vercel.app/ |
| IMDb Sentiment Analysis | https://imdbmoviereviewssentimentpredictor.vercel.app/ |
| Laptop Price Prediction | https://laptop-price-prediction-project.vercel.app/ |

---

# Projects

## 1. Customer Churn Prediction

### Overview

A binary classification application that predicts whether a telecom customer is likely to churn (leave the service).

The model uses customer demographics, subscribed services, contract information, tenure, and billing details.

### Dataset Information

- Total Records: 7,043
- Original Columns: 21
- Target Variable: Churn
- Target Encoding: No = 0, Yes = 1

### Data Preprocessing

- Converted TotalCharges into numeric format.
- Replaced No internet service with No in relevant service columns.
- Removed the customerID column.
- Handled missing values.
- Applied StandardScaler to numerical features.
- Applied OneHotEncoder to categorical features.
- Used an 80/20 train-test split with stratification.

### Machine Learning Algorithms

The following classification algorithms were compared:

1. Logistic Regression
2. K-Nearest Neighbors (KNN)
3. Extra Trees Classifier
4. AdaBoost Classifier
5. XGBoost Classifier

### Model Evaluation

Models were compared using 3-fold Stratified Cross-Validation.

| Model | CV Accuracy | CV Weighted F1 |
|---|---:|---:|
| Logistic Regression | 0.8017 | 0.7949 |
| Extra Trees | 0.7977 | 0.7898 |
| AdaBoost | 0.7884 | 0.7819 |
| KNN | 0.7859 | 0.7730 |
| XGBoost | 0.7804 | 0.7754 |

**Selected Model:** Logistic Regression.

Test-set accuracy: Approximately 80%.

### Application Features

- Customer information input.
- Customer churn prediction.
- Classification of customers into churn and non-churn categories.
- Machine learning-based prediction.

### Saved Model

`CustomerChurnPredictionModel.pkl`

The saved model bundle contains:

- Trained classification model.
- StandardScaler.
- OneHotEncoder.
- Numerical and categorical feature information.
- Encoded feature names.

---

## 2. Customer Segmentation using K-Means Clustering

### Overview

An unsupervised machine learning project that groups customers according to their annual income and spending behaviour.

The objective is to identify different customer segments that businesses can use for targeted marketing and customer engagement strategies.

### Dataset Information

- Total Records: 200
- Total Columns: 5
- Dataset: Mall Customers Dataset

### Features Used

- Annual Income (k$)
- Spending Score (1-100)

### Exploratory Data Analysis

The project includes:

- Gender distribution analysis.
- Age distribution.
- Annual income distribution.
- Spending score distribution.
- Correlation matrix.
- Annual income versus spending score visualization.

### Machine Learning Methodology

1. Selected relevant clustering features.
2. Applied StandardScaler.
3. Used the Elbow Method to determine an appropriate number of clusters.
4. Evaluated different cluster counts using Silhouette Scores.
5. Implemented K-Means clustering with five clusters.
6. Analysed customer groups using cluster summaries.

### Algorithm

**K-Means Clustering**

Parameters:

- Number of clusters: 5
- Initialization: K-Means++
- Random State: 42
- N_init: 10

### Model Evaluation

Silhouette Score: **0.55466**

### Identified Customer Segments

| Cluster | Customers | Avg. Age | Avg. Income | Avg. Spending |
|---|---:|---:|---:|---:|
| 0 | 81 | 43 | 55 | 50 |
| 1 | 39 | 33 | 87 | 82 |
| 2 | 22 | 25 | 26 | 79 |
| 3 | 35 | 41 | 88 | 17 |
| 4 | 23 | 45 | 26 | 21 |

### Business Insights

- Cluster 0: Moderate-income, moderate-spending customers.
- Cluster 1: High-income, high-spending customers.
- Cluster 2: Low-income, high-spending customers.
- Cluster 3: High-income, low-spending customers.
- Cluster 4: Low-income, low-spending customers.

These segments can help businesses develop targeted marketing campaigns, personalized offers, and customer retention strategies.

### Output File

`ALL_customer_segments.csv`

Contains customer information along with their assigned cluster labels.

---

## 3. E-commerce Sales Prediction

### Overview

A regression-based machine learning project that predicts e-commerce order revenue using product, pricing, customer, and order-related information.

The objective is to estimate revenue based on different order attributes.

### Dataset Information

- Total Records: 5,000
- Total Columns: 12
- Target Variable: Revenue

### Features Used

- Product Category
- Region
- Quantity
- Unit Price
- Discount
- Payment Method
- Order Year
- Order Month
- Order Day
- Order Day of Week

### Data Preprocessing

- Inspected missing values and duplicates.
- Converted order dates into separate date-related features.
- Prepared numerical and categorical features.
- Applied StandardScaler.
- Applied OneHotEncoder.
- Used an 80/20 train-test split.
- Prepared consistent feature columns for training and testing.

### Machine Learning Algorithms

The following regression algorithms were compared:

1. Linear Regression
2. Decision Tree Regressor
3. AdaBoost Regressor
4. Random Forest Regressor
5. XGBoost Regressor

### Model Evaluation

| Model | Cross-Validation R² |
|---|---:|
| XGBoost Regressor | 0.998469 |
| Random Forest Regressor | 0.998154 |
| Decision Tree Regressor | 0.994247 |
| AdaBoost Regressor | 0.947989 |
| Linear Regression | 0.867281 |

**Selected Model:** XGBoost Regressor.

### Test Set Results

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.998426 |
| MAE | 22.5866 |
| RMSE | 32.5648 |

### Additional Implementation

- Regression model comparison.
- Cross-validation.
- MLflow experiment tracking.
- Model serialization.

### Saved Model Files

- `best_revenue_prediction_model.pkl`
- `data_preprocessing.pkl`

---

## 4. IMDb Movie Reviews Sentiment Analysis

### Overview

A Natural Language Processing (NLP) project that analyses movie reviews and predicts whether the expressed sentiment is positive or negative.

The application accepts textual reviews and classifies their sentiment using a trained machine learning model.

### Dataset Information

- Approximately 1,000 movie reviews.
- Text Column: text
- Target Column: sentiment
- Sentiment Classes: Positive and Negative.

### NLP Preprocessing and Feature Extraction

- Loaded and explored textual data.
- Analysed positive and negative reviews.
- Generated word clouds.
- Used NLTK stop words.
- Converted textual data into numerical representations using TF-IDF.
- Encoded sentiment labels.

### Feature Extraction

**TF-IDF Vectorization**

Configuration:

- Maximum Features: 2500
- Stop Words: English

### Machine Learning Algorithms

1. Logistic Regression
2. Decision Tree Classifier
3. AdaBoost Classifier
4. Extra Trees Classifier
5. XGBoost Classifier
6. K-Nearest Neighbors

### Model Evaluation

| Model | CV Accuracy | CV Weighted F1 |
|---|---:|---:|
| Logistic Regression | 0.7922 | 0.7925 |
| AdaBoost | 0.7434 | 0.7436 |
| XGBoost | 0.7421 | 0.7425 |
| Extra Trees | 0.7194 | 0.7051 |
| KNN | 0.6821 | 0.6732 |
| Decision Tree | 0.6196 | 0.5857 |

**Selected Model:** Logistic Regression.

### Test Set Evaluation

| Sentiment | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| Positive | 0.85 | 0.83 | 0.84 |
| Negative | 0.86 | 0.88 | 0.87 |

Overall Accuracy: Approximately 85%.

### Application Features

- Text-based movie review input.
- NLP-based text processing.
- Positive sentiment prediction.
- Negative sentiment prediction.

### Model Components

The prediction system requires:

- Trained Logistic Regression model.
- Fitted TF-IDF Vectorizer.

Both artifacts must be loaded during prediction to ensure that new reviews are transformed consistently with the training data.

---

## 5. Laptop Price Prediction

### Overview

A regression-based machine learning application that predicts laptop prices based on their technical specifications.

Users can provide laptop specifications and obtain an estimated laptop price.

### Dataset Information

- Initial Records: 920
- Initial Columns: 11
- Final Cleaned Records: 886
- Records After Documented Price Outlier Filtering: 832
- Target Variable: Price (INR)

### Features Used

- Brand
- Processor Brand
- Processor Family
- Processor Generation
- RAM
- Operating System
- Storage
- Display
- Built-in Software
- Warranty
- Other cleaned laptop specification features.

### Data Cleaning and Preprocessing

- Removed unnecessary index columns.
- Standardized column names.
- Handled missing values.
- Converted laptop prices into numeric values.
- Cleaned and extracted laptop specification information.
- Applied IQR-based price outlier filtering.
- Prepared numerical and categorical features.

### Machine Learning Algorithms

The project compares multiple regression algorithms:

1. Linear Regression
2. Ridge Regression
3. Decision Tree Regressor
4. Random Forest Regressor
5. Extra Trees Regressor
6. AdaBoost Regressor
7. Gradient Boosting Regressor
8. K-Nearest Neighbors Regressor
9. XGBoost Regressor

### Machine Learning Pipeline

The selected workflow uses:

- ColumnTransformer
- StandardScaler
- OneHotEncoder
- XGBoost Regressor
- Scikit-learn Pipeline

### Model Evaluation

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.8822 |
| MAE | ₹8,503.47 |
| RMSE | ₹13,275.69 |

### Application Features

- Laptop brand selection.
- Processor specification selection.
- RAM selection.
- Storage selection.
- Operating system selection.
- Other laptop specification inputs.
- Estimated laptop price prediction.

### Saved Model

`LaptopPricePredictionModel.pkl`

The serialized pipeline contains the preprocessing and trained regression model.

---

# Technology Stack

The following technologies and libraries are used across these projects.

### Programming Language

- Python

### Data Analysis and Manipulation

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn
- WordCloud

### Machine Learning

- Scikit-learn
- XGBoost

### Natural Language Processing

- NLTK
- TF-IDF Vectorizer

### Model Serialization

- Pickle
- Joblib

### Experiment Tracking

- MLflow

### Deployment

- Vercel

---

# General Machine Learning Workflow

The projects follow a practical machine learning development workflow:

1. **Data Collection:** Loading datasets using Pandas.
2. **Data Inspection:** Understanding dataset structure, columns, data types, and missing values.
3. **Data Cleaning:** Handling missing values, duplicates, incorrect data types, and irrelevant features.
4. **Exploratory Data Analysis:** Analysing distributions, relationships, and patterns using visualizations.
5. **Feature Engineering:** Selecting and transforming relevant features.
6. **Data Preprocessing:** Applying scaling, encoding, and text vectorization where required.
7. **Train-Test Split:** Dividing the dataset into training and testing sets.
8. **Model Training:** Training multiple machine learning algorithms.
9. **Model Comparison:** Comparing models using suitable evaluation metrics and cross-validation.
10. **Model Evaluation:** Evaluating the selected model using unseen test data.
11. **Model Serialization:** Saving trained models and preprocessing objects.
12. **Deployment:** Integrating the saved models into web applications and deploying them on Vercel.

---

# Running the Projects Locally

### 1. Clone the Repository

```bash
git clone https://github.com/omsatyawanpathakgit/YOUR_REPOSITORY_NAME.git
```

### 2. Navigate to the Project Directory

```bash
cd YOUR_REPOSITORY_NAME
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

If the project contains a requirements.txt file:

```bash
pip install -r requirements.txt
```

Otherwise, install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost joblib nltk wordcloud mlflow
```

### 6. Run the Application

For a Flask application, the command may be:

```bash
python app.py
```

The exact command depends on the entry-point file of the individual project.

---

# Deployment

All five project applications are deployed using **Vercel**.

The general deployment architecture consists of:

- **Frontend:** HTML and CSS for the user interface.
- **Backend:** Python Flask API for handling requests and predictions.
- **Machine Learning Models:** Serialized `.pkl` files.
- **Preprocessing:** Saved encoders, scalers, vectorizers, or complete pipelines.
- **Deployment Platform:** Vercel.

The backend receives user inputs, processes the data using the appropriate preprocessing components, generates predictions using the trained machine learning model, and returns the results to the frontend.

Each project may have its own deployment configuration depending on its model size, dependencies, and application structure.

---

# Suggested Repository Structure

```text
data-science-projects-part-2/
│
├── Customer-Churn-Prediction/
│   ├── api/
│   ├── frontend/
│   ├── CustomerChurnPredictionModel.pkl
│   └── requirements.txt
│
├── Customer-Segmentation/
│   ├── api/
│   ├── frontend/
│   ├── ALL_customer_segments.csv
│   └── requirements.txt
│
├── Ecommerce-Sales-Prediction/
│   ├── api/
│   ├── frontend/
│   ├── best_revenue_prediction_model.pkl
│   ├── data_preprocessing.pkl
│   └── requirements.txt
│
├── IMDb-Sentiment-Analysis/
│   ├── api/
│   ├── frontend/
│   ├── model.pkl
│   ├── vectorizer.pkl
│   └── requirements.txt
│
├── Laptop-Price-Prediction/
│   ├── api/
│   ├── frontend/
│   ├── LaptopPricePredictionModel.pkl
│   └── requirements.txt
│
├── README.md
└── .gitignore
```

*Note: This is an illustrative structure. Actual folders and model filenames may differ.*

---

# Future Improvements

Potential improvements across these projects include:

- Improving model performance through hyperparameter tuning.
- Adding more comprehensive input validation.
- Improving frontend responsiveness and user experience.
- Adding prediction explanations and visualizations.
- Implementing model versioning.
- Monitoring model performance.
- Adding automated testing.
- Improving application performance and deployment reliability.

---

# Author

**Om Satyawan Pathak**

- Email: omsatyawanpathakgit@gmail.com
- GitHub: [omsatyawanpathakgit](https://github.com/omsatyawanpathakgit)
- LinkedIn: [Om Satyawan Pathak](https://www.linkedin.com/in/om-satyawan-pathak-029b02368/)

---

## Disclaimer

These projects are developed for educational, learning, and portfolio purposes.

The predictions generated by the machine learning models are estimates based on the datasets and training methodologies used during development. They should not be considered guaranteed outcomes or substitutes for professional business decisions.
