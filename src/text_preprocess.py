import os
import re
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

# Get current directory
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Path to dataset using relative paths
DATA_PATH = os.path.join(base_dir, 'data', 'emotions.csv')

# Download NLTK resources if not already downloaded
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Enhanced text cleaning function
def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove punctuation and special characters
    text = re.sub(r'[^\w\s]', '', text)
    
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # Tokenize
    tokens = nltk.word_tokenize(text)
    
    # Remove stopwords and lemmatize
    cleaned_tokens = [lemmatizer.lemmatize(token) for token in tokens if token not in stop_words]
    
    # Join tokens back into text
    cleaned_text = ' '.join(cleaned_tokens)
    
    return cleaned_text

def load_and_clean():
    df = pd.read_csv(DATA_PATH)
    # Ensure proper column names exist (based on actual CSV)
    if 'text' not in df.columns or 'label' not in df.columns:
        raise ValueError("Dataset must have columns: text, label")
    
    # Apply enhanced text preprocessing
    df['text'] = df['text'].astype(str).apply(clean_text)
    df['label'] = df['label'].astype(str).str.lower().str.strip()
    return df

def preprocess(df):
    X = df['text']
    y = df['label']

    # Encode labels
    le = LabelEncoder()
    y = le.fit_transform(y)

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Convert text to TF-IDF features with improved parameters
    vectorizer = TfidfVectorizer(
        max_features=7500,
        ngram_range=(1, 3),
        min_df=2,
        max_df=0.95,
        sublinear_tf=True
    )
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    return X_train_tfidf, X_test_tfidf, y_train, y_test, vectorizer, le