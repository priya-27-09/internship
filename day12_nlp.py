
import pandas as pd
import urllib.request
import zipfile
from io import BytesIO

# Download the public SMS Spam dataset
url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"

print("Downloading SMS Spam dataset...")
response = urllib.request.urlopen(url)
zip_data = BytesIO(response.read())

# Extract and load the dataset
with zipfile.ZipFile(zip_data) as z:
    file_name = next(
        name for name in z.namelist()
        if name.endswith("SMSSpamCollection")
    )
    with z.open(file_name) as file:
        df = pd.read_csv(
            file,
            sep="\t",
            names=["label", "message"]
        )

print("\nDataset loaded successfully!")
print(df.head())
print("\nDataset shape:", df.shape)
print("\nLabel distribution:")
print(df["label"].value_counts())



import re
import string

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"\d+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    return text

# Apply text cleaning
df["clean_message"] = df["message"].apply(clean_text)

print("\nOriginal message:")
print(df["message"].iloc[0])

print("\nCleaned message:")
print(df["clean_message"].iloc[0])


from sklearn.feature_extraction.text import TfidfVectorizer

# Tokenisation example
sample_text = "Machine learning is interesting"
tokens = sample_text.split()

print("\nTokens:")
print(tokens)

# Convert text into TF-IDF features
vectorizer = TfidfVectorizer(stop_words="english")

X = vectorizer.fit_transform(df["clean_message"])

print("\nTF-IDF shape:", X.shape)
print("\nSample feature names:")
print(vectorizer.get_feature_names_out()[:15])



from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Convert labels: ham = 0, spam = 1
y = df["label"].map({"ham": 0, "spam": 1})

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train Naive Bayes model
model = MultinomialNB()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate model
print("\nNaive Bayes Model Results")
print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Ham", "Spam"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))



# Test custom SMS messages
test_messages = [
    "Congratulations! You won a free iPhone. Claim now!",
    "Hey, are you coming to college tomorrow?",
    "URGENT! You have won a cash prize. Call now!"
]

# Clean and transform messages
cleaned_messages = [clean_text(msg) for msg in test_messages]
message_features = vectorizer.transform(cleaned_messages)

# Predict messages
predictions = model.predict(message_features)

print("\nCustom Message Predictions:")

for message, prediction in zip(test_messages, predictions):
    result = "SPAM" if prediction == 1 else "HAM"
    print(f"\nMessage: {message}")
    print(f"Prediction: {result}")


import joblib

# Save model and vectorizer together
joblib.dump(
    {
        "model": model,
        "vectorizer": vectorizer
    },
    "day12_spam_model.joblib"
)

print("\nModel and vectorizer saved successfully!")
