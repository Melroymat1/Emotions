import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

# Get current directory
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Path to dataset using relative paths
CSV_PATH = os.path.join(base_dir, 'data', 'emotions.csv')

# Load dataset
df = pd.read_csv(CSV_PATH)

# Preprocessing
df['text'] = df['text'].astype(str).str.lower().str.strip()
df['label'] = df['label'].astype(str).str.lower().str.strip()

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.2, random_state=42)

# Vectorization with better parameters
vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Model training with class weights to handle imbalance
model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train_vec, y_train)

# Predictions
y_pred = model.predict(X_test_vec)

# Evaluation
print("✅ Training Complete!")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Save model & vectorizer using relative paths
model_path = os.path.join(base_dir, 'models', 'lr_model.pkl')
vectorizer_path = os.path.join(base_dir, 'models', 'tfidf_vectorizer.pkl')

joblib.dump(model, model_path)
joblib.dump(vectorizer, vectorizer_path)

print(f"\nModel and vectorizer saved to {base_dir}/models/")
