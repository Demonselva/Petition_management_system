import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
import pandas as pd

data = {
    "petition_text": [
        "The roads are full of potholes, making it unsafe for vehicles.",
        "We need more doctors and better medical equipment in hospitals.",
        "Public schools lack proper facilities and experienced teachers.",
        "Crime rates are increasing. We demand more police patrols in our area.",
        "The government should improve the waste disposal system.",
        "Our hospital does not have an emergency ward, and patients are suffering.",
        "Schools should have modern libraries and access to online learning resources.",
        "There should be stricter laws against public harassment and crime.",
        "Water supply is inconsistent in our area. Authorities should take action.",
        "The lack of fire safety equipment in buildings is dangerous for residents."
    ],
    "category": [
        "Infrastructure",
        "Healthcare",
        "Education",
        "Law & Order",
        "Infrastructure",
        "Healthcare",
        "Education",
        "Law & Order",
        "Infrastructure",
        "Law & Order"
    ]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Split data
X_train, X_test, y_train, y_test = train_test_split(df["petition_text"], df["category"], test_size=0.2, random_state=42)

# Create TF-IDF Vectorizer
vectorizer = TfidfVectorizer()
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Train SVM model
model = SVC(kernel='linear', C=1.0, probability=True)
model.fit(X_train_tfidf, y_train)

# Save the trained model
with open("petition_classifier.pkl", "wb") as model_file:
    pickle.dump(model, model_file)

# Save the vectorizer
with open("tfidf_vectorizer.pkl", "wb") as vec_file:
    pickle.dump(vectorizer, vec_file)

print("✅ Model and vectorizer saved successfully!")
