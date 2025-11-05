import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';
import './EmotionChart.css';

const EmotionChart = ({ emotionHistory }) => {
  // Transform emotion history data for the line chart
  const chartData = emotionHistory.map((entry, index) => {
    const dataPoint = {
      sentence: `Sentence ${index + 1}`,
      fullSentence: entry.sentence
    };
    
    // Add emotion values for this data point
    entry.emotions.forEach(emotion => {
      dataPoint[emotion.emotion] = emotion.confidence;
    });
    
    return dataPoint;
  });

  // Get unique emotions from all history entries
  const uniqueEmotions = [...new Set(
    emotionHistory.flatMap(entry => entry.emotions.map(e => e.emotion))
  )];

  const emotionColors = {
    joy: '#FFD700',
    sadness: '#4169E1',
    anger: '#DC143C',
    fear: '#8B4513',
    surprise: '#FF69B4',
    disgust: '#8B008B'
  };

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      const data = payload[0].payload;
      return (
        <div className="custom-tooltip">
          <p className="tooltip-sentence">{data.fullSentence}</p>
          {payload.map((entry, index) => (
            <p key={index} style={{ color: entry.color }}>
              {entry.dataKey}: {entry.value}%
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  return (
    <div className="emotion-chart-container">
      <ResponsiveContainer width="100%" height={400}>
        <LineChart
          data={chartData}
          margin={{
            top: 20,
            right: 30,
            left: 20,
            bottom: 60
          }}
        >
          <CartesianGrid strokeDasharray="3 3" stroke="#e0e7ff" />
          <XAxis 
            dataKey="sentence" 
            stroke="#6b7280"
            fontSize={12}
            angle={-45}
            textAnchor="end"
            height={80}
          />
          <YAxis 
            stroke="#6b7280"
            fontSize={12}
            label={{ value: 'Confidence (%)', angle: -90, position: 'insideLeft' }}
          />
          <Tooltip content={<CustomTooltip />} />
          <Legend 
            wrapperStyle={{ paddingTop: '20px' }}
            iconType="line"
          />
          
          {uniqueEmotions.map((emotion) => (
            <Line
              key={emotion}
              type="monotone"
              dataKey={emotion}
              stroke={emotionColors[emotion] || '#6B7280'}
              strokeWidth={3}
              dot={{ fill: emotionColors[emotion] || '#6B7280', strokeWidth: 2, r: 6 }}
              activeDot={{ r: 8, stroke: emotionColors[emotion] || '#6B7280', strokeWidth: 2 }}
              animationDuration={1000}
              animationEasing="ease-in-out"
            />
          ))}
        </LineChart>
      </ResponsiveContainer>
      
      {chartData.length === 0 && (
        <div className="chart-placeholder">
          <p>Analyze some text to see emotion trends here!</p>
        </div>
      )}
    </div>
  );
};

export default EmotionChart;