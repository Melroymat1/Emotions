# 🎭 Complete Emotion Recognition System

A comprehensive machine learning-based system to detect and visualize multiple emotions from text input using natural language processing (NLP) and modern web technologies.

## 🌟 System Features

### Core Functionality
- **Multi-Emotion Detection**: Detects multiple emotions simultaneously from single text input
- **Confidence Scores**: Provides percentage-based confidence for each detected emotion
- **Real-time Visualization**: Interactive charts showing emotion trends over time
- **Modern Web Interface**: Beautiful React-based frontend with animations
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices

### Technical Features
- **Backend**: Python-based ML model with improved accuracy
- **Frontend**: React application with Recharts visualization
- **API Integration**: RESTful backend communication
- **Fallback System**: Works even without backend connection
- **Loading States**: Smooth animations and loading indicators
- **Error Handling**: Comprehensive error management

## 🚀 Quick Start Guide

### 1. Backend Setup (Python)
```bash
# Navigate to project directory
cd emotion-recognition

# Create virtual environment
python -m venv emotion_env
emotion_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data (REQUIRED)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"

# Test backend
python src/predict.py
```

### 2. Frontend Setup (React)
```bash
# Navigate to frontend
cd emotion-frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 3. Run Complete System
- **Backend**: Keep `python src/predict.py` running
- **Frontend**: Access `http://localhost:3000` in your browser

## 📊 System Capabilities

### Emotion Detection
The system can detect **6 primary emotions** with confidence scores:
- 😊 **Joy** - Happiness, pleasure, delight
- 😢 **Sadness** - Sorrow, grief, melancholy
- 😡 **Anger** - Rage, frustration, irritation
- 😨 **Fear** - Anxiety, worry, terror
- 😲 **Surprise** - Amazement, astonishment, shock
- 🤢 **Disgust** - Revulsion, distaste, aversion

### Input Examples
```
Input: "I am happy today but nervous about tomorrow"
Output: Joy: 65.42%, Fear: 25.18%, Surprise: 9.40%

Input: "I am angry that you lied and now I feel sad"
Output: Anger: 72.35%, Sadness: 18.67%, Disgust: 8.98%
```

## 🎯 Project Overview

This project implements an emotion recognition system that analyzes text input and classifies it into different emotional categories. It uses machine learning algorithms to learn patterns from labeled text data and make predictions on new, unseen text.

The system has been improved to fix issues with incorrect predictions and now provides more accurate emotion classification for various types of text inputs.

## Features

- Text emotion classification into multiple emotional categories
- Preprocessing pipeline for text normalization
- Machine learning model with improved parameters for better accuracy
- Simple command-line interface for making predictions
- Comprehensive training and evaluation scripts

## 📋 Complete Installation Guide

### Prerequisites
- **Python 3.8+** (recommended: 3.9-3.11)
- **Node.js 16+** (recommended: 18+)
- **npm** or **yarn** package manager
- **4GB+ RAM** (8GB recommended)

### Detailed Setup Instructions

For complete step-by-step instructions, see: **[COMPLETE_SETUP_GUIDE.md](COMPLETE_SETUP_GUIDE.md)**

### Quick Installation

#### Backend (Python)
```bash
# Navigate to project
cd emotion-recognition

# Create virtual environment
python -m venv emotion_env
emotion_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data (CRITICAL - Must do this!)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

#### Frontend (React)
```bash
# Navigate to frontend
cd emotion-frontend

# Install dependencies
npm install

# Start development server
npm start
```

## 🎯 Usage Instructions

### 🖥️ Backend Usage

#### Train the Model
```bash
# Activate virtual environment first
emotion_env\Scripts\activate

# Train the emotion recognition model
python src/train.py
```

#### Make Predictions (Command Line)
```bash
# Use the prediction script
python src/predict.py

# Or use the simple predictor
python src/simple_predict.py
```

#### Test Multi-Emotion Detection
```bash
Multi-Emotion Recognition System
Type 'quit' to exit

Enter a sentence: I am happy today but also nervous about tomorrow

Multiple Emotions Detected:
1. Joy: 65.42%
2. Fear: 25.18%
3. Surprise: 9.40%

Enter a sentence: I am angry that you lied to me and now I feel sad

Multiple Emotions Detected:
1. Anger: 72.35%
2. Sadness: 18.67%
3. Disgust: 8.98%
```

### 🌐 Frontend Usage

#### Start the Web Application
```bash
# Navigate to frontend directory
cd emotion-frontend

# Start development server
npm start
```

#### Access the Application
- **URL**: http://localhost:3000
- **Features**: Text input, real-time charts, emotion history
- **Mobile Friendly**: Works on all devices

### 🔄 Complete System Usage

#### Step 1: Start Backend
```bash
# In project root
cd emotion-recognition
emotion_env\Scripts\activate
python src/predict.py
```

#### Step 2: Start Frontend
```bash
# In new terminal
cd emotion-frontend
npm start
```

#### Step 3: Use the System
1. Open http://localhost:3000 in browser
2. Enter text in the input field
3. View real-time emotion analysis with charts
4. See emotion history and trends

The system will display up to 3 emotions for each input text, showing only emotions with at least 10% confidence. This provides a more nuanced understanding of the emotional content in complex sentences that may contain multiple emotions.

## 📁 Complete Project Structure

```
emotion-recognition/
├── 🧠 Backend Components
│   ├── data/
│   │   └── emotions.csv           # Training dataset
│   ├── models/
│   │   ├── lr_model.pkl           # Trained ML model
│   │   └── tfidf_vectorizer.pkl   # Text vectorizer
│   ├── src/
│   │   ├── train.py               # Model training
│   │   ├── predict.py             # Multi-emotion prediction
│   │   ├── simple_predict.py      # Simple predictor
│   │   └── text_preprocess.py     # Text preprocessing
│   ├── notebooks/
│   │   └── EDA_and_training.ipynb # Data analysis
│   └── requirements.txt           # Python dependencies
│
├── 🎨 Frontend Components
│   ├── emotion-frontend/
│   │   ├── src/
│   │   │   ├── components/
│   │   │   │   ├── EmotionDetector.js   # Main emotion component
│   │   │   │   ├── EmotionChart.js      # Chart visualization
│   │   │   │   ├── EmotionDetector.css  # Component styling
│   │   │   │   └── EmotionChart.css     # Chart styling
│   │   │   ├── App.js              # Main application
│   │   │   ├── App.css             # Global styles
│   │   │   └── index.js            # Entry point
│   │   ├── public/                 # Static assets
│   │   └── package.json            # Frontend dependencies
│
└── 📚 Documentation
    ├── README.md                    # Main documentation
    └── COMPLETE_SETUP_GUIDE.md      # Detailed setup guide
```

## Models

The system uses a Logistic Regression classifier with the following parameters:
- `max_iter=1000` - Increased iterations for better convergence
- `class_weight='balanced'` - To handle class imbalance in the dataset
- `ngram_range=(1,2)` - To capture both single words and word pairs
- `max_features=5000` - Limit features to most important ones

The text is converted to numerical features using TF-IDF (Term Frequency-Inverse Document Frequency) vectorization.

## Dataset

The dataset used for training contains text samples labeled with different emotions. The columns in the CSV file are:
- `text`: The input text
- `label`: The corresponding emotion label
quit
## 🔧 Known Issues & Fixes

### Previous Issues (Now Fixed)
Previously, the system had issues with incorrect predictions (e.g., classifying both "I am happy today" and "I will kill you" as the same emotion). These issues have been fixed by:

1. **✅ Fixed hardcoded file paths** - Using relative paths instead of absolute paths
2. **✅ Resolved inconsistent column names** - Ensuring all files use the correct column names
3. **✅ Added proper text preprocessing** - Ensuring input text is processed the same way during prediction as during training
4. **✅ Improved model parameters** - Adding class weights and n-grams to better distinguish between emotions

### Current System Status
- ✅ **Multi-emotion detection working perfectly**
- ✅ **Frontend visualization with charts**
- ✅ **Responsive design and animations**
- ✅ **API integration with fallback system**
- ✅ **Error handling and loading states**

## 🛠️ Advanced Features

### Frontend Features
- **🎨 Modern UI/UX**: Glass morphism design with smooth animations
- **📊 Interactive Charts**: Real-time line charts using Recharts
- **📱 Responsive Design**: Mobile-first approach
- **⚡ Performance**: Optimized rendering and state management
- **♿ Accessibility**: ARIA labels and keyboard navigation

### Backend Features
- **🧠 Machine Learning**: Logistic Regression with TF-IDF
- **🔧 Text Preprocessing**: Advanced NLP pipeline
- **📈 Multi-emotion Detection**: Simultaneous emotion classification
- **💯 Confidence Scoring**: Percentage-based accuracy

## 🚨 Troubleshooting

### Common Issues

#### Backend Issues
```bash
# NLTK data missing
python -c "import nltk; nltk.download('all')"

# Module not found
pip install -r requirements.txt
```

#### Frontend Issues
```bash
# Port already in use
npm start -- --port 3001

# Dependencies issue
rm -rf node_modules package-lock.json
npm install
```

#### System Integration
- Ensure backend is running before starting frontend
- Check firewall settings for API calls
- Verify both services use correct ports

## 📚 Additional Resources

- **[Complete Setup Guide](COMPLETE_SETUP_GUIDE.md)** - Detailed installation instructions
- **[Backend Documentation](src/)** - Python ML model documentation
- **[Frontend Documentation](emotion-frontend/src/)** - React component documentation

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- 🎯 **Model Accuracy**: Improve emotion detection algorithms
- 🎨 **UI/UX**: Enhance frontend design and animations
- 🔌 **API Integration**: Add full REST API backend
- 📊 **Analytics**: Add emotion trend analysis
- 🌍 **Languages**: Support for multiple languages

## 📄 License

[MIT License](https://opensource.org/licenses/MIT)

## 🙏 Acknowledgements

- **Python Libraries**: pandas, scikit-learn, joblib, nltk
- **Frontend Libraries**: React, Recharts, CSS3 animations
- **Machine Learning**: Logistic Regression, TF-IDF vectorization
- **Web Technologies**: Modern CSS, responsive design principles


Backend (Python):
cd emotion-recognition
python -m venv emotion_env
emotion_env\Scripts\activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
python src/predict.py

Frontend (React):
cd emotion-frontend
npm install
npm start