# 🎭 Complete Emotion Recognition System Setup Guide

This guide provides step-by-step instructions to set up and run the complete emotion recognition system, including both backend and frontend components.

## 📋 Table of Contents
- [System Overview](#system-overview)
- [Prerequisites](#prerequisites)
- [Backend Setup](#backend-setup)
- [Frontend Setup](#frontend-setup)
- [Running the Complete System](#running-the-complete-system)
- [API Integration](#api-integration)
- [Troubleshooting](#troubleshooting)
- [Project Structure](#project-structure)

## 🎯 System Overview

This emotion recognition system consists of:
- **Backend**: Python-based ML model for emotion detection
- **Frontend**: React application with beautiful UI and charts
- **API**: RESTful endpoint for emotion analysis
- **Visualization**: Interactive charts showing emotion trends

## 🔧 Prerequisites

### Required Software
- **Python 3.8+** (recommended: 3.9-3.11)
- **Node.js 16+** (recommended: 18+)
- **npm** or **yarn** package manager
- **Git** (optional, for version control)

### System Requirements
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: 2GB free space
- **Internet**: Required for initial package installation

## 🚀 Backend Setup

### Step 1: Navigate to Project Directory
```bash
cd c:\Users\HP\OneDrive\Desktop\New folder\Emotions\emotion-recognition
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv emotion_env

# Activate virtual environment
# On Windows:
emotion_env\Scripts\activate
# On macOS/Linux:
# source emotion_env/bin/activate
```

### Step 3: Install Backend Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Or install individually:
pip install pandas scikit-learn matplotlib seaborn joblib nltk
```

### Step 4: Download NLTK Data (Required)
```bash
# Start Python interactive shell
python

# In Python shell, run:
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
exit()
```

### Step 5: Train the Model (Optional - if models don't exist)
```bash
# Train the emotion detection model
python src/train.py
```

### Step 6: Test Backend
```bash
# Run the prediction script to test
python src/predict.py

# Or use the simple predictor
python src/simple_predict.py
```

## 🎨 Frontend Setup

### Step 1: Navigate to Frontend Directory
```bash
cd emotion-frontend
```

### Step 2: Install Frontend Dependencies
```bash
# Install all required packages
npm install

# The following packages should be installed automatically:
# - recharts (for charts)
# - axios (for API calls)
# - react (core framework)
```

### Step 3: Start Development Server
```bash
# Start the React development server
npm start
```

The frontend will open automatically at: **http://localhost:3000**

## 🔄 Running the Complete System

### Method 1: Manual Start (Recommended for Development)

**Terminal 1 - Backend:**
```bash
# Navigate to project root
cd c:\Users\HP\OneDrive\Desktop\New folder\Emotions\emotion-recognition

# Activate virtual environment (if created)
emotion_env\Scripts\activate

# Start the prediction system
python src/predict.py
```

**Terminal 2 - Frontend:**
```bash
# Navigate to frontend
cd emotion-frontend

# Start React development server
npm start
```

### Method 2: Quick Start (Using Batch Script)
```bash
# Run the installation script (installs dependencies)
install_deps.bat
```

## 🔌 API Integration

### Backend API Endpoint
The frontend expects the backend to provide an API endpoint at:
- **URL**: `http://localhost:8000/analyze-emotions`
- **Method**: `POST`
- **Request Body**: `{"text": "your text here"}`
- **Response**: `{"emotions": {"joy": 0.8, "sadness": 0.2, "anger": 0.1}}`

### Current Implementation
The frontend currently uses a smart fallback system:
1. **First**: Attempts to connect to backend API
2. **Fallback**: Uses keyword-based simulation if backend unavailable

### To Add Full API Support
You'll need to create a Flask/FastAPI backend. Here's a basic template:

```python
# Save as api_server.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

# Load your trained model
model = joblib.load('models/emotion_model.pkl')
vectorizer = joblib.load('models/tfidf_vectorizer.pkl')

@app.route('/analyze-emotions', methods=['POST'])
def analyze_emotions():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        # Preprocess text
        processed_text = preprocess_text(text)  # Add your preprocessing
        
        # Get prediction probabilities
        text_vectorized = vectorizer.transform([processed_text])
        probabilities = model.predict_proba(text_vectorized)[0]
        
        # Create emotion dictionary
        emotions = {}
        for i, emotion in enumerate(model.classes_):
            emotions[emotion] = float(probabilities[i])
        
        return jsonify({"emotions": emotions})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=8000)
```

## 🛠️ Troubleshooting

### Common Issues

#### 1. Backend Issues
**Problem**: `ModuleNotFoundError`
**Solution**: 
```bash
# Ensure virtual environment is activated
emotion_env\Scripts\activate

# Reinstall requirements
pip install -r requirements.txt
```

**Problem**: NLTK data not found
**Solution**:
```python
import nltk
nltk.download('all')
```

#### 2. Frontend Issues
**Problem**: `npm install` fails
**Solution**:
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and package-lock.json
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

**Problem**: Port 3000 already in use
**Solution**:
```bash
# Use different port
npm start -- --port 3001
```

#### 3. CORS Issues (API Integration)
**Problem**: Frontend can't connect to backend
**Solution**: Add CORS support to your backend:
```python
from flask_cors import CORS
CORS(app)
```

### Performance Tips
- **Close unnecessary applications** to free up RAM
- **Use Chrome/Firefox** for best frontend performance
- **Keep terminal windows open** while running the system
- **Check firewall settings** if API calls fail

## 📁 Project Structure

```
emotion-recognition/
├── 📁 Backend Components
│   ├── src/
│   │   ├── train.py              # Model training
│   │   ├── predict.py            # Prediction script
│   │   ├── simple_predict.py     # Simple predictor
│   │   └── text_preprocess.py     # Text preprocessing
│   ├── models/                   # Trained models
│   ├── data/                     # Training data
│   └── requirements.txt          # Python dependencies
│
├── 🎨 Frontend Components
│   ├── emotion-frontend/
│   │   ├── src/
│   │   │   ├── components/
│   │   │   │   ├── EmotionDetector.js   # Main component
│   │   │   │   ├── EmotionChart.js      # Chart component
│   │   │   │   └── *.css                  # Styling
│   │   │   ├── App.js              # Main app
│   │   │   └── index.js            # Entry point
│   │   ├── public/                 # Static assets
│   │   └── package.json            # Frontend dependencies
│
└── 📚 Documentation
    ├── README.md                   # Original README
    └── COMPLETE_SETUP_GUIDE.md     # This guide
```

## 🎯 Next Steps

1. **Test the system** with various text inputs
2. **Train custom models** with your own data
3. **Deploy to production** (Heroku, AWS, etc.)
4. **Add user authentication** for multi-user support
5. **Implement advanced features** like:
   - Sentiment analysis
   - Emotion intensity tracking
   - User emotion history
   - Data export functionality

## 📞 Support

If you encounter any issues:
1. Check the **Troubleshooting** section above
2. Ensure all **prerequisites** are installed
3. Verify **file paths** are correct
4. Check **terminal output** for error messages

---

**🎉 Congratulations!** Your emotion recognition system should now be fully operational. Enjoy analyzing emotions with your powerful new tool!