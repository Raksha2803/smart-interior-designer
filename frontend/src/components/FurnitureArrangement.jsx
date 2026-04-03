import React, { useState } from 'react';
import { Layout, Loader, Ruler } from 'lucide-react';
import { designAPI } from '../services/api';

function FurnitureArrangement() {
  const [roomType, setRoomType] = useState('living room');
  const [dimensions, setDimensions] = useState('');
  const [style, setStyle] = useState('modern');
  const [suggestions, setSuggestions] = useState(null);
  const [loading, setLoading] = useState(false);

  const roomTypes = [
    'living room', 'bedroom', 'kitchen', 'bathroom',
    'dining room', 'home office', 'nursery'
  ];

  const styles = [
    'modern', 'traditional', 'industrial', 'scandinavian',
    'bohemian', 'minimalist', 'rustic', 'mid-century'
  ];

  const handleGenerate = async () => {
    if (!dimensions.trim()) {
      alert('Please enter room dimensions!');
      return;
    }

    setLoading(true);
    try {
      const response = await designAPI.suggestFurniture(roomType, dimensions, style);
      setSuggestions(response.suggestions);
    } catch (error) {
      alert('Error generating furniture arrangement: ' + error.message);
      console.error('Furniture error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">
          Furniture Arrangement Guide
        </h2>
        <p className="text-gray-600">
          Get personalized furniture layout suggestions for your space 
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Input Section */}
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Room Type
            </label>
            <select
              value={roomType}
              onChange={(e) => setRoomType(e.target.value)}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              {roomTypes.map(type => (
                <option key={type} value={type}>
                  {type.charAt(0).toUpperCase() + type.slice(1)}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2 flex items-center">
              <Ruler className="w-4 h-4 mr-2" />
              Room Dimensions
            </label>
            <input
              type="text"
              value={dimensions}
              onChange={(e) => setDimensions(e.target.value)}
              placeholder="E.g., 15ft x 12ft or 4.5m x 3.6m"
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
            <p className="text-xs text-gray-500 mt-1">
              Include ceiling height if relevant (e.g., 15ft x 12ft with 10ft ceilings)
            </p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Design Style
            </label>
            <select
              value={style}
              onChange={(e) => setStyle(e.target.value)}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              {styles.map(s => (
                <option key={s} value={s}>
                  {s.charAt(0).toUpperCase() + s.slice(1)}
                </option>
              ))}
            </select>
          </div>

          <button
            onClick={handleGenerate}
            disabled={loading || !dimensions.trim()}
            className="w-full py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
          >
            {loading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Generating...</span>
              </>
            ) : (
              <>
                <Layout className="w-5 h-5" />
                <span>Get Suggestions </span>
              </>
            )}
          </button>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h4 className="text-sm font-semibold text-blue-900 mb-2">Tips:</h4>
            <ul className="text-xs text-blue-800 space-y-1">
              <li>• Measure your room accurately including door and window locations</li>
              <li>• Consider natural light sources</li>
              <li>• Think about traffic flow and daily activities</li>
              <li>• Note any architectural features (fireplaces, built-ins, etc.)</li>
            </ul>
          </div>
        </div>

        {/* Suggestions Display */}
        <div className="bg-gray-50 rounded-lg p-6">
          {loading ? (
            <div className="text-center py-12">
              <Loader className="w-12 h-12 text-indigo-500 animate-spin mx-auto mb-4" />
              <p className="text-gray-600">Analyzing your space...</p>
            </div>
          ) : suggestions ? (
            <div className="prose prose-sm max-w-none">
              <div className="bg-white rounded-lg p-6 shadow-sm">
                <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
                  <Layout className="w-5 h-5 mr-2 text-indigo-500" />
                  Furniture Arrangement Suggestions
                </h3>
                <div className="text-gray-700 whitespace-pre-wrap leading-relaxed">
                  {suggestions}
                </div>
              </div>
            </div>
          ) : (
            <div className="text-center py-12 text-gray-400">
              <Layout className="w-16 h-16 mx-auto mb-4 opacity-50" />
              <p>Your furniture arrangement suggestions will appear here</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default FurnitureArrangement;
