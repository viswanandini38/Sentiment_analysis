# 🎬 AI-Powered Movie Review Sentiment Analysis

An intelligent Machine Learning application that predicts the sentiment of movie reviews using Natural Language Processing (NLP). The system classifies reviews as **Positive**, **Negative**, or **Mixed/Neutral (heuristic)** and provides confidence scores along with an interactive graphical user interface.

---

## 📌 Project Overview

This project uses **Natural Language Processing (NLP)** and **Machine Learning** to analyze movie reviews from the IMDb dataset. Reviews are preprocessed, transformed into numerical features using TF-IDF, and classified using a Logistic Regression model.

The application also provides a user-friendly GUI built with Tkinter that allows users to enter reviews and instantly view sentiment predictions.

---

## 🚀 Features

- ✅ Movie Review Sentiment Prediction
- ✅ Positive & Negative Sentiment Detection
- ✅ Mixed/Neutral Detection (Based on Probability Threshold)
- ✅ Confidence Score
- ✅ Positive & Negative Probability Scores
- ✅ Interactive Tkinter GUI
- ✅ Prediction History
- ✅ Export Prediction Results to Text File
- ✅ Progress Bars for Sentiment Scores
- ✅ Text Preprocessing using NLTK
- ✅ Model Saving using Joblib
- ✅ Confusion Matrix Visualization
- ✅ Classification Report Generation

---

## 🛠️ Technologies Used

- Python 3.x
- Scikit-learn
- Pandas
- NLTK
- Tkinter
- Joblib
- Matplotlib
- Regular Expressions (re)

---

## 📂 Dataset

Dataset Used:

**IMDb Movie Reviews Dataset**

- 50,000 Movie Reviews
- Binary Sentiment Labels
  - Positive
  - Negative

The Mixed/Neutral category is generated using a probability-based heuristic since the original dataset contains only binary labels.

---

## 🧠 Machine Learning Workflow

1. Load IMDb Dataset
2. Clean Text
   - Remove HTML tags
   - Remove special characters
   - Convert to lowercase
   - Remove stopwords
3. Convert text into TF-IDF vectors
4. Train Logistic Regression model
5. Predict sentiment
6. Display confidence scores
7. Export prediction results

---

## 📊 Model Evaluation

The project evaluates the trained model using:

- Accuracy Score
- Classification Report
- Precision
- Recall
- F1-Score
- Confusion Matrix

---

## 🖥️ GUI Features

- Movie review input
- Analyze Sentiment button
- Clear button
- Export Result button
- Prediction History
- Positive Score Progress Bar
- Negative Score Progress Bar
- Confidence Percentage
- Model Loaded Status

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
screenshots/

Home.png
Positive.png
Negative.png
Mixed.png
ConfusionMatrix.png
```

---

## 📁 Project Structure

```
SentimentAnalysis/
│
├── sentiment_analysis.py
├── sentiment_gui.py
├── sentiment_model.pkl
├── vectorizer.pkl
├── IMDB Dataset.csv
├── README.md
└── screenshots/
```

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/viswanandini38/Sentiment_analysis.git
```

### Install Dependencies

```bash
pip install pandas
pip install scikit-learn
pip install nltk
pip install matplotlib
pip install joblib
```

### Download Stopwords

```python
import nltk
nltk.download('stopwords')
```

---

## ▶️ Run Model Training

```bash
python sentiment_analysis.py
```

---

## ▶️ Launch GUI

```bash
python sentiment_gui.py
```

---

## 📈 Example Output

Input Review

```
The acting was excellent, but the storyline became predictable towards the end.
```

Output

```
Sentiment:
😐 Mixed / Neutral Review

Confidence:
74.83%

Positive Score:
58.61%

Negative Score:
41.39%
```

---

## 📌 Future Enhancements

- Deep Learning using LSTM/BERT
- Multilingual Sentiment Analysis
- Speech-to-Text Review Prediction
- Web Deployment using Flask or Streamlit
- Three-Class Training Dataset (Positive, Neutral, Negative)

---

## 👩‍💻 Developer

**Viswa Nandini**

B.Tech Student

Machine Learning | Artificial Intelligence | Python Developer

---

## ⭐ If you like this project

Please consider giving this repository a ⭐ on GitHub.