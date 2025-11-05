import React, { useState, useEffect } from 'react';
import axios from 'axios';
import EmotionChart from './EmotionChart';
import './EmotionDetector.css';

const EmotionDetector = () => {
  const [textInput, setTextInput] = useState('');
  const [emotions, setEmotions] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [emotionHistory, setEmotionHistory] = useState([]);

  const API_ENDPOINT = 'http://localhost:5000/analyze-emotions'; // Adjust this to your actual API endpoint

  const analyzeEmotions = async () => {
    if (!textInput.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    setLoading(true);
    setError('');

    try {
      // Try to connect to the actual backend first
      const response = await fetch('http://localhost:8000/analyze-emotions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: textInput }),
      });

      if (!response.ok) {
        throw new Error('Backend API not available');
      }

      const data = await response.json();
      
      if (data.emotions && Object.keys(data.emotions).length > 0) {
        const emotionData = Object.entries(data.emotions)
          .map(([emotion, confidence]) => ({
            emotion,
            confidence: Math.round(confidence * 100),
            timestamp: new Date().toISOString()
          }))
          .filter(item => item.confidence >= 10) // Only show emotions with >= 10% confidence
          .sort((a, b) => b.confidence - a.confidence);

        setEmotions(emotionData);
        
        // Add to history for line chart
        setEmotionHistory(prev => [...prev, {
          sentence: textInput.substring(0, 50) + (textInput.length > 50 ? '...' : ''),
          emotions: emotionData,
          timestamp: new Date().toISOString()
        }]);
      } else {
        setEmotions([]);
        setError('No strong emotions detected');
      }
    } catch (err) {
      console.log('Backend not available, using simulation...');
      // Fallback to simulation if backend is not available
      try {
        const response = await simulateEmotionAnalysis(textInput);
        
        if (response.emotions && Object.keys(response.emotions).length > 0) {
          const emotionData = Object.entries(response.emotions)
            .map(([emotion, confidence]) => ({
              emotion,
              confidence: Math.round(confidence * 100),
              timestamp: new Date().toISOString()
            }))
            .filter(item => item.confidence >= 10) // Only show emotions with >= 10% confidence
            .sort((a, b) => b.confidence - a.confidence);

          setEmotions(emotionData);
          
          // Add to history for line chart
          setEmotionHistory(prev => [...prev, {
            sentence: textInput.substring(0, 50) + (textInput.length > 50 ? '...' : ''),
            emotions: emotionData,
            timestamp: new Date().toISOString()
          }]);
        } else {
          setEmotions([]);
          setError('No strong emotions detected');
        }
      } catch (simError) {
        setError('Failed to analyze emotions. Please try again.');
        console.error('Error analyzing emotions:', simError);
      }
    } finally {
      setLoading(false);
    }
  };

  // Simulate API response - replace with actual API call
  const simulateEmotionAnalysis = async (text) => {
    // Simulate network delay
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    // Simulate emotion detection based on keywords
    const emotions = {};
    const lowerText = text.toLowerCase();
    
    if (lowerText.includes('happy') || lowerText.includes('joy') || lowerText.includes('excited')) {
      emotions.joy = 0.8;
    }
    if (lowerText.includes('sad') || lowerText.includes('depressed') || lowerText.includes('upset')) {
      emotions.sadness = 0.7;
    }
    if (lowerText.includes('angry') || lowerText.includes('furious') || lowerText.includes('mad')) {
      emotions.anger = 0.75;
    }
    if (lowerText.includes('scared') || lowerText.includes('afraid') || lowerText.includes('nervous')) {
      emotions.fear = 0.65;
    }
    if (lowerText.includes('surprised') || lowerText.includes('amazed') || lowerText.includes('shocked')) {
      emotions.surprise = 0.6;
    }
    if (lowerText.includes('disgusted') || lowerText.includes('repulsed') || lowerText.includes('gross')) {
      emotions.disgust = 0.55;
    }
    
    // If no specific emotions found, add some random ones for demo
    if (Object.keys(emotions).length === 0) {
      emotions.joy = Math.random() * 0.4 + 0.2;
      emotions.sadness = Math.random() * 0.3 + 0.1;
      emotions.anger = Math.random() * 0.2 + 0.1;
    }
    
    return { emotions };
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    analyzeEmotions();
  };

  const clearHistory = () => {
    setEmotionHistory([]);
    setEmotions([]);
  };

  return (
    <div className="emotion-detector">
      <div className="container">
        <div className="header">
          <h1 className="title">Multi-Emotion Detector</h1>
          <p className="subtitle">Analyze text to detect multiple emotions with confidence scores</p>
        </div>

        <div className="input-section">
          <form onSubmit={handleSubmit} className="input-form">
            <div className="input-group">
              <textarea
                value={textInput}
                onChange={(e) => setTextInput(e.target.value)}
                placeholder="Enter your text here to analyze emotions... (e.g., 'I am happy today but also nervous about tomorrow')"
                className="text-input"
                rows="4"
                disabled={loading}
              />
              <div className="button-group">
                <button 
                  type="submit" 
                  className="analyze-button"
                  disabled={loading || !textInput.trim()}
                >
                  {loading ? 'Analyzing...' : 'Analyze Emotions'}
                </button>
                {emotionHistory.length > 0 && (
                  <button 
                    type="button" 
                    onClick={clearHistory}
                    className="clear-button"
                  >
                    Clear History
                  </button>
                )}
              </div>
            </div>
          </form>

          {loading && (
            <div className="loading-container">
              <div className="loading-spinner"></div>
              <p>Analyzing emotions...</p>
            </div>
          )}

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}
        </div>

        {emotions.length > 0 && (
          <div className="results-section">
            <h3 className="results-title">Detected Emotions</h3>
            <div className="emotion-cards">
              {emotions.map((emotion, index) => (
                <div 
                  key={emotion.emotion} 
                  className="emotion-card"
                  style={{ animationDelay: `${index * 0.1}s` }}
                >
                  <div className="emotion-header">
                    <span className="emotion-name">{emotion.emotion}</span>
                    <span className="emotion-confidence">{emotion.confidence}%</span>
                  </div>
                  <div className="emotion-bar">
                    <div 
                      className="emotion-fill"
                      style={{ 
                        width: `${emotion.confidence}%`,
                        backgroundColor: getEmotionColor(emotion.emotion)
                      }}
                    ></div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {emotionHistory.length > 0 && (
          <div className="chart-section">
            <h3 className="chart-title">Emotion History</h3>
            <EmotionChart emotionHistory={emotionHistory} />
          </div>
        )}
      </div>
    </div>
  );
};

const getEmotionColor = (emotion) => {
  const colors = {
    joy: '#FFD700',
    sadness: '#4169E1',
    anger: '#DC143C',
    fear: '#8B4513',
    surprise: '#FF69B4',
    disgust: '#8B008B'
  };
  return colors[emotion] || '#6B7280';
};

export default EmotionDetector;