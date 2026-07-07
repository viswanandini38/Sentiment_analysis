import pandas as pd
from sklearn.model_selection import train_test_split
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import joblib

nltk.download('stopwords')

# Load dataset
df = pd.read_csv("IMDB Dataset.csv")

# Display first 5 rows
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# First 10 rows
print("\nFirst 10 Rows:")
print(df.head(10))

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Convert sentiment labels into numbers
df['sentiment'] = df['sentiment'].map({
    'negative': 0,
    'positive': 1
})

print("\nAfter Converting Labels:")
print(df.head())
# Separate input (review) and output (sentiment)
X = df['review']
y = df['sentiment']

print("\nFirst Review:")
print(X.iloc[0])

print("\nFirst Label:")
print(y.iloc[0])
# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Reviews:", len(X_train))
print("Testing Reviews:", len(X_test))
# Load English stopwords
stop_words = set(stopwords.words('english'))

def clean_text(text):

    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)

    # Keep only letters
    text = re.sub(r'[^a-zA-Z]', ' ', text)

    # Convert to lowercase
    text = text.lower()

    # Split into words
    words = text.split()

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    # Join words back into a sentence
    return " ".join(words)
X_train = X_train.apply(clean_text)
X_test = X_test.apply(clean_text)

print("\nCleaned First Review:")
print(X_train.iloc[0])
# Create TF-IDF Vectorizer
vectorizer = TfidfVectorizer(max_features=5000)

# Convert text into numerical features
X_train_features = vectorizer.fit_transform(X_train)
X_test_features = vectorizer.transform(X_test)

print("\nTraining Feature Shape:")
print(X_train_features.shape)

print("\nTesting Feature Shape:")
print(X_test_features.shape)
# Create Logistic Regression model
model = LogisticRegression(max_iter=1000)

# Train the model
model.fit(X_train_features, y_train)

print("\nModel trained successfully!")
# Predict on test data
predictions = model.predict(X_test_features)

print("\nFirst 10 Predictions:")
print(predictions[:10])
# Calculate model accuracy
accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:")
print(accuracy)
print("\nClassification Report:")
print(classification_report(y_test, predictions))
cm = confusion_matrix(y_test, predictions)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Negative", "Positive"]
)

disp.plot(cmap="Blues")
plt.title("Confusion Matrix")
plt.show()
# Test with your own review
new_review = "Worst movie ever. It was boring and a waste of time."

# Clean the review
new_review = clean_text(new_review)

# Convert to TF-IDF
new_review_features = vectorizer.transform([new_review])

# Predict
prediction = model.predict(new_review_features)

if prediction[0] == 1:
    print("\nPrediction: Positive Review 😊")
else:
    print("\nPrediction: Negative Review 😞")
# Save the trained model
joblib.dump(model, "sentiment_model.pkl")

# Save the TF-IDF vectorizer
joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel and Vectorizer saved successfully!")
