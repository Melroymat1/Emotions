import joblib
import os
import re
import numpy as np

# Get current directory
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load saved model & vectorizer using relative paths
model_path = os.path.join(base_dir, 'models', 'lr_model.pkl')
vectorizer_path = os.path.join(base_dir, 'models', 'tfidf_vectorizer.pkl')

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

# Get emotion labels from model classes
emotion_labels = model.classes_

# Common English stop words (simplified list)
stop_words = {'a', 'an', 'the', 'and', 'or', 'but', 'if', 'because', 'as', 'what', 
              'which', 'this', 'that', 'these', 'those', 'then', 'just', 'so', 'than', 'such',
              'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 
              'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'too',
              'very', 'can', 'will', 'should', 'now', 'i', 'me', 'my', 'myself', 'we', 'our', 
              'ours', 'ourselves', 'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 
              'his', 'himself', 'she', 'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 
              'them', 'their', 'theirs', 'themselves', 'am', 'is', 'are', 'was', 'were', 'be', 
              'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'to', 
              'from', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once'}

# Enhanced text cleaning function (without NLTK)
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
    
    # Simple tokenization by splitting on whitespace
    tokens = text.split()
    
    # Remove stop words
    cleaned_tokens = [token for token in tokens if token not in stop_words]
    
    # Join tokens back into text
    cleaned_text = ' '.join(cleaned_tokens)
    
    return cleaned_text

# Emotion keywords dictionary to improve prediction
emotion_keywords = {
    'joy': ['happy', 'joy', 'delighted', 'pleased', 'glad', 'cheerful', 'content', 'satisfied', 'excited', 'love',
           'wonderful', 'fantastic', 'great', 'awesome', 'excellent', 'amazing', 'smile', 'laugh', 'enjoy', 'celebrate'],
    'sadness': ['sad', 'unhappy', 'depressed', 'miserable', 'gloomy', 'heartbroken', 'grief', 'sorrow', 'disappointed',
               'crying', 'tears', 'upset', 'lonely', 'despair', 'regret', 'hurt', 'pain', 'suffering', 'lost', 'miss'],
    'anger': ['angry', 'furious', 'outraged', 'annoyed', 'irritated', 'enraged', 'mad', 'hostile', 'bitter',
             'hate', 'rage', 'frustrated', 'upset', 'temper', 'offended', 'aggressive', 'violent', 'fury', 'wrath'],
    'fear': ['afraid', 'scared', 'frightened', 'terrified', 'anxious', 'worried', 'nervous', 'panic', 'dread',
            'horror', 'terror', 'alarmed', 'threatened', 'insecure', 'uneasy', 'phobia', 'nightmare', 'concern'],
    'surprise': ['surprised', 'amazed', 'astonished', 'shocked', 'stunned', 'unexpected', 'startled',
                'wow', 'unbelievable', 'incredible', 'sudden', 'wonder', 'disbelief', 'speechless', 'unpredicted'],
    'disgust': ['disgusted', 'revolted', 'repulsed', 'sickened', 'loathing', 'hate', 'dislike',
               'gross', 'nasty', 'offensive', 'repulsive', 'distaste', 'aversion', 'repugnant', 'nauseating']
}

# Function to adjust probabilities based on keyword presence
def adjust_probabilities(text, probabilities):
    adjusted_probs = probabilities.copy()
    
    # Check for emotion keywords in the text
    for emotion, keywords in emotion_keywords.items():
        if emotion in emotion_labels:
            emotion_idx = np.where(emotion_labels == emotion)[0][0]
            
            # Count keyword matches
            keyword_count = sum(1 for keyword in keywords if keyword in text.split())
            
            # Adjust probability based on keyword presence
            if keyword_count > 0:
                boost = min(0.25, 0.05 * keyword_count)  # Cap the boost at 0.25
                adjusted_probs[emotion_idx] += boost
    
    # Normalize probabilities to sum to 1
    adjusted_probs = adjusted_probs / adjusted_probs.sum()
    
    return adjusted_probs

# Function to analyze sentence structure for better emotion detection
def analyze_sentence_structure(text, probabilities):
    adjusted_probs = probabilities.copy()
    
    # Check for exclamation marks (often indicate strong emotions like joy, anger, surprise)
    if '!' in text:
        exclamation_count = text.count('!')
        # Boost joy, anger, and surprise based on exclamation marks
        for emotion in ['joy', 'anger', 'surprise']:
            if emotion in emotion_labels:
                emotion_idx = np.where(emotion_labels == emotion)[0][0]
                adjusted_probs[emotion_idx] += min(0.1, 0.02 * exclamation_count)
    
    # Check for question marks (can indicate surprise or fear)
    if '?' in text:
        question_count = text.count('?')
        # Boost surprise and fear based on question marks
        for emotion in ['surprise', 'fear']:
            if emotion in emotion_labels:
                emotion_idx = np.where(emotion_labels == emotion)[0][0]
                adjusted_probs[emotion_idx] += min(0.1, 0.02 * question_count)
    
    # Check for capitalized words (can indicate emphasis/strong emotion)
    caps_words = sum(1 for word in text.split() if word.isupper() and len(word) > 1)
    if caps_words > 0:
        # Boost anger, joy, and surprise based on capitalized words
        for emotion in ['anger', 'joy', 'surprise']:
            if emotion in emotion_labels:
                emotion_idx = np.where(emotion_labels == emotion)[0][0]
                adjusted_probs[emotion_idx] += min(0.15, 0.03 * caps_words)
    
    # Normalize probabilities to sum to 1
    adjusted_probs = adjusted_probs / adjusted_probs.sum()
    
    return adjusted_probs

print("Advanced Multi-Emotion Recognition System")
print("Type 'quit' to exit\n")

while True:
    text = input("Enter a sentence: ")
    if text.lower() == "quit":
        break

    # Store original text for sentence structure analysis
    original_text = text
    
    # Apply enhanced text preprocessing
    cleaned_text = clean_text(text)
    
    # Make prediction
    text_vec = vectorizer.transform([cleaned_text])
    
    # Get probabilities for all emotions
    probabilities = model.predict_proba(text_vec)[0]
    
    # Adjust probabilities based on keyword presence
    adjusted_probs = adjust_probabilities(text.lower(), probabilities)
    
    # Further adjust based on sentence structure
    final_probs = analyze_sentence_structure(original_text, adjusted_probs)
    
    # Get top 3 emotions (or all if less than 3)
    num_emotions = min(3, len(emotion_labels))
    top_indices = np.argsort(final_probs)[::-1][:num_emotions]
    
    # Display multiple emotions with confidence scores
    print(f"\nMultiple Emotions Detected:")
    for i, idx in enumerate(top_indices):
        emotion = emotion_labels[idx]
        confidence = final_probs[idx] * 100
        if confidence >= 10:  # Only show emotions with at least 10% confidence
            print(f"{i+1}. {emotion.capitalize()}: {confidence:.2f}%")
    print()