import tkinter as tk
from tkinter import ttk
from tkinter import messagebox, filedialog
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords
nltk.download('stopwords')

# Load model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Stopwords
stop_words = set(stopwords.words('english'))

# Text Cleaning
def clean_text(text):
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    text = text.lower()
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

latest_review = ""
latest_sentiment = ""
latest_confidence = ""
latest_positive = ""
latest_negative = ""

total_reviews = 0
positive_reviews = 0
negative_reviews = 0
mixed_reviews = 0
# Analyze Sentiment
# Analyze Sentiment
def analyze_sentiment():

    global latest_review
    global latest_sentiment
    global latest_confidence
    global latest_positive
    global latest_negative

    global total_reviews
    global positive_reviews
    global negative_reviews
    global mixed_reviews

    review = text_box.get("1.0", tk.END).strip()

    if review == "":
        messagebox.showwarning("Warning", "Please enter a review!")
        return

    # Clean review
    cleaned_review = clean_text(review)

    # Convert to TF-IDF
    review_features = vectorizer.transform([cleaned_review])

    # Prediction
    prediction = model.predict(review_features)
    probability = model.predict_proba(review_features)

    negative_prob = probability[0][0]
    positive_prob = probability[0][1]

    # Calculate confidence
    confidence = max(probability[0]) * 100

    # Difference between probabilities
    difference = abs(positive_prob - negative_prob)

    # Mixed / Neutral Detection
    if difference < 0.20:
        sentiment = "😐 Mixed / Neutral Review"
        color="orange"
        mixed_reviews+=1

    elif prediction[0]==1:
         sentiment = "😊 Positive Review"
         color="green"
         positive_reviews+=1

    else:
         sentiment = "😞 Negative Review"
         color="red"
         negative_reviews+=1

    total_reviews+=1

    # Save latest prediction details for Export
    latest_review = review
    latest_sentiment = sentiment
    latest_confidence = f"{confidence:.2f}%"
    latest_positive = f"{positive_prob*100:.2f}%"
    latest_negative = f"{negative_prob*100:.2f}%"

    # Show prediction
    result_label.config(
        text=sentiment,
        fg=color
    )

    # Add to History
    history_listbox.insert(tk.END, sentiment)

    # Keep only latest 10 predictions
    if history_listbox.size() > 10:
        history_listbox.delete(0)

    # Show confidence and probabilities
    confidence_label.config(
        text=(
            f"Confidence : {confidence:.2f}%\n"
            f"Positive : {positive_prob*100:.2f}%\n"
            f"Negative : {negative_prob*100:.2f}%"
        )
    )

    stats_label.config(
    text=
    f"Total Reviews : {total_reviews}\n"
    f"😊 Positive : {positive_reviews}\n"
    f"😞 Negative : {negative_reviews}\n"
    f"😐 Mixed : {mixed_reviews}"
)

    # Update Progress Bars
    positive_bar["value"] = positive_prob * 100
    negative_bar["value"] = negative_prob * 100

# Clear Text
def clear_text():
    text_box.delete("1.0", tk.END)

    result_label.config(text="")
    confidence_label.config(text="")

    positive_bar["value"] = 0
    negative_bar["value"] = 0

def export_result():

    if latest_sentiment == "":
        messagebox.showwarning(
            "Warning",
            "No prediction available to export."
        )
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:

        with open(file, "w", encoding="utf-8") as f:

            f.write("AI Movie Review Sentiment Analysis\n")
            f.write("=" * 40 + "\n\n")

            f.write("Review:\n")
            f.write(latest_review + "\n\n")

            f.write("Prediction:\n")
            f.write(latest_sentiment + "\n\n")

            f.write(f"Confidence : {latest_confidence}\n")
            f.write(f"Positive Score : {latest_positive}\n")
            f.write(f"Negative Score : {latest_negative}\n")

        messagebox.showinfo(
            "Success",
            "Result exported successfully!"
        )


# Main Window
root = tk.Tk()
style = ttk.Style()

style.theme_use("clam")

style.configure(
    "green.Horizontal.TProgressbar",
     troughcolor="white",
     background="green",
     lightcolor="green",
     darkcolor="green",
     bordercolor="gray",
     thickness=18
)

style.configure(
    "red.Horizontal.TProgressbar",
    troughcolor="white",
    background="red",
    lightcolor="red",
    darkcolor="red",
    bordercolor="gray",
    thickness=18
)
root.title("🎬 AI-Powered Movie Review Sentiment Analyzer")
root.geometry("900x750")
root.resizable(False, False)
root.configure(bg="#EAF4FC")

# Title
title = tk.Label(
    root,
    text="🎬 AI Movie Review Sentiment Analysis",
    font=("Arial", 22, "bold"),
    bg="#EAF4FC",
    fg="navy"
)
title.pack(pady=15)

# Subtitle
subtitle = tk.Label(
    root,
    text="Enter a movie review to predict its sentiment",
    font=("Arial", 12),
    bg="#EAF4FC"
)
subtitle.pack()

# Status
status_label = tk.Label(
    root,
    text="🟢 Model Loaded Successfully",
    font=("Arial", 11, "bold"),
    bg="#EAF4FC",
    fg="green"
)
status_label.pack(pady=5)

# Text Box + Scrollbar
text_frame = tk.Frame(root)

text_box = tk.Text(
    text_frame,
    height=12,
    width=75,
    font=("Arial", 11),
    wrap="word"
)

scrollbar = tk.Scrollbar(
    text_frame,
    command=text_box.yview
)

text_box.configure(
    yscrollcommand=scrollbar.set
)

text_box.pack(side="left")
scrollbar.pack(side="right", fill="y")

text_frame.pack(pady=15)
button_frame = tk.Frame(root, bg="#EAF4FC")
button_frame.pack()

# Analyze Button
analyze_button = tk.Button(
    button_frame,
    text="Analyze Sentiment",
    font=("Arial", 13, "bold"),
    bg="#1565C0",
    fg="white",
    command=analyze_sentiment
)
analyze_button.grid(row=0,column=0,padx=8)

# Clear Button
clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    bg="orange",
    fg="white",
    command=clear_text
)
clear_button.grid(row=0,column=1,padx=8)

export_button = tk.Button(
    button_frame,
    text="Export Result",
    font=("Arial", 12),
    bg="green",
    fg="white",
    command=export_result
)
export_button.grid(row=0,column=2,padx=8)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#EAF4FC"
)
result_label.pack(pady=10)

# Confidence
confidence_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#EAF4FC",
    fg="purple",
    justify="center"
)
confidence_label.pack()

# ---------------- Progress Bars ---------------- #

positive_text = tk.Label(
    root,
    text="Positive Score",
    font=("Arial", 11, "bold"),
    bg="#EAF4FC",
    fg="green"
)
positive_text.pack()

positive_bar = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100,
    style="green.Horizontal.TProgressbar"

)
positive_bar.pack(pady=5)

negative_text = tk.Label(
    root,
    text="Negative Score",
    font=("Arial", 11, "bold"),
    bg="#EAF4FC",
    fg="red"
)
negative_text.pack()

negative_bar = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100,
    style="red.Horizontal.TProgressbar"

)
negative_bar.pack(pady=10)

# Prediction History Title
history_title = tk.Label(
    root,
    text="Prediction History",
    font=("Arial", 13, "bold"),
    bg="#EAF4FC",
    fg="navy"
)
history_title.pack(pady=(20, 5))

# History Listbox
history_listbox = tk.Listbox(
    root,
    width=60,
    height=6,
    font=("Arial", 11)
)
history_listbox.pack()

stats_title = tk.Label(
    root,
    text="📊 Statistics",
    font=("Arial", 13, "bold"),
    bg="#EAF4FC",
    fg="navy"
)
stats_title.pack(pady=(15, 5))

stats_label = tk.Label(
    root,
    text="Total Reviews : 0\n😊 Positive : 0\n😞 Negative : 0\n😐 Mixed : 0",
    font=("Arial", 11),
    bg="#EAF4FC",
    justify="left"
)
stats_label.pack()

# Exit Button
exit_button = tk.Button(
    button_frame,
    text="Exit",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=root.destroy
)
exit_button.grid(row=0,column=3,padx=8)

# Developer Name
developer = tk.Label(
    root,
    text="Developed by Viswa Nandini",
    font=("Arial", 10, "italic"),
    bg="#EAF4FC",
    fg="gray"
)
developer.pack(side="bottom", pady=10)

root.mainloop()