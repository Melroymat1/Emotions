import re

# Emotion keywords dictionary for prediction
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

# Clean text function
def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove punctuation and special characters (but keep ! and ? for analysis)
    text_for_analysis = text
    text = re.sub(r'[^\w\s]', '', text)
    
    return text, text_for_analysis

# Function to predict emotions based on keywords
def predict_emotions(text):
    # Clean the text
    cleaned_text, text_for_analysis = clean_text(text)
    
    # Initialize emotion scores
    emotion_scores = {emotion: 0 for emotion in emotion_keywords}
    
    # Count keyword matches for each emotion
    for emotion, keywords in emotion_keywords.items():
        for keyword in keywords:
            if keyword in cleaned_text.split():
                emotion_scores[emotion] += 1
    
    # Analyze sentence structure
    # Check for exclamation marks (often indicate strong emotions like joy, anger, surprise)
    if '!' in text_for_analysis:
        exclamation_count = text_for_analysis.count('!')
        for emotion in ['joy', 'anger', 'surprise']:
            emotion_scores[emotion] += exclamation_count
    
    # Check for question marks (can indicate surprise or fear)
    if '?' in text_for_analysis:
        question_count = text_for_analysis.count('?')
        for emotion in ['surprise', 'fear']:
            emotion_scores[emotion] += question_count
    
    # Check for capitalized words (can indicate emphasis/strong emotion)
    caps_words = sum(1 for word in text.split() if word.isupper() and len(word) > 1)
    if caps_words > 0:
        for emotion in ['anger', 'joy', 'surprise']:
            emotion_scores[emotion] += caps_words * 2
    
    # Convert scores to percentages
    total_score = sum(emotion_scores.values())
    if total_score == 0:
        # If no keywords found, assign default values
        emotion_scores = {
            'joy': 20,
            'sadness': 20,
            'anger': 15,
            'fear': 15,
            'surprise': 15,
            'disgust': 15
        }
        total_score = sum(emotion_scores.values())
    
    emotion_percentages = {emotion: (score / total_score) * 100 for emotion, score in emotion_scores.items()}
    
    # Sort emotions by percentage
    sorted_emotions = sorted(emotion_percentages.items(), key=lambda x: x[1], reverse=True)
    
    return sorted_emotions

print("Simple Multi-Emotion Recognition System")
print("Type 'quit' to exit\n")

while True:
    text = input("Enter a sentence: ")
    if text.lower() == "quit":
        break
    
    # Predict emotions
    emotions = predict_emotions(text)
    
    # Display multiple emotions with confidence scores
    print(f"\nMultiple Emotions Detected:")
    count = 0
    for i, (emotion, confidence) in enumerate(emotions):
        if confidence >= 10:  # Only show emotions with at least 10% confidence
            print(f"{count+1}. {emotion.capitalize()}: {confidence:.2f}%")
            count += 1
            if count >= 3:  # Show at most 3 emotions
                break
    print()