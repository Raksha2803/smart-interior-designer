import React, { useState } from 'react';
import { Palette, Loader, Sparkles } from 'lucide-react';
import { designAPI } from '../services/api';

function MoodBoard() {
  const [preferences, setPreferences] = useState('');
  const [moodboard, setMoodboard] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    if (!preferences.trim()) {
      alert('Please describe your style preferences!');
      return;
    }

    setLoading(true);
    try {
      const response = await designAPI.generateMoodboard(preferences);
      setMoodboard(response.moodboard);
    } catch (error) {
      alert('Error generating moodboard: ' + error.message);
      console.error('Moodboard error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">
          Create Your Mood Board
        </h2>
        <p className="text-gray-600">
          Describe your vision and get a complete color palette and design guide 
        </p>
      </div>

      <div className="space-y-6">
        {/* Input Section */}
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Describe Your Style and Preferences
            </label>
            <textarea
              value={preferences}
              onChange={(e) => setPreferences(e.target.value)}
              placeholder="E.g., I love natural materials, earthy tones, lots of plants, cozy and warm atmosphere, minimalist but not cold..."
              className="w-full h-32 border border-gray-300 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>

          <button
            onClick={handleGenerate}
            disabled={loading || !preferences.trim()}
            className="py-3 px-6 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2"
          >
            {loading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Generating...</span>
              </>
            ) : (
              <>
                <Sparkles className="w-5 h-5" />
                <span>Generate Mood Board </span>
              </>
            )}
          </button>
        </div>

        {/* Moodboard Display */}
        {loading ? (
          <div className="text-center py-12">
            <Loader className="w-12 h-12 text-indigo-500 animate-spin mx-auto mb-4" />
            <p className="text-gray-600">Creating your mood board...</p>
          </div>
        ) : moodboard ? (
          <div className="space-y-6">
            {/* Style Header */}
            <div className="bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg p-6">
              <h3 className="text-2xl font-bold mb-2">{moodboard.style}</h3>
              <p className="text-indigo-100">{moodboard.description}</p>
            </div>

            {/* Color Palette */}
            {moodboard.color_palette && moodboard.color_palette.length > 0 && (
              <div className="bg-white border border-gray-200 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
                  <Palette className="w-5 h-5 mr-2" />
                  Color Palette
                </h4>
                <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
                  {moodboard.color_palette.map((color, index) => (
                    <div key={index} className="text-center">
                      <div
                        className="w-full h-24 rounded-lg shadow-md mb-2"
                        style={{ backgroundColor: color.hex }}
                      ></div>
                      <p className="text-sm font-medium text-gray-800">{color.name}</p>
                      <p className="text-xs text-gray-500">{color.hex}</p>
                      <p className="text-xs text-gray-600 mt-1">{color.usage}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Materials */}
            {moodboard.materials && moodboard.materials.length > 0 && (
              <div className="bg-white border border-gray-200 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-800 mb-3">Materials & Textures</h4>
                <div className="flex flex-wrap gap-2">
                  {moodboard.materials.map((material, index) => (
                    <span key={index} className="px-4 py-2 bg-gray-100 text-gray-700 rounded-full text-sm">
                      {material}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Key Elements */}
            {moodboard.key_elements && moodboard.key_elements.length > 0 && (
              <div className="bg-white border border-gray-200 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-800 mb-3">Key Design Elements</h4>
                <ul className="space-y-2">
                  {moodboard.key_elements.map((element, index) => (
                    <li key={index} className="flex items-center text-gray-700">
                      <span className="w-2 h-2 bg-indigo-500 rounded-full mr-3"></span>
                      {element}
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* Furniture Suggestions */}
            {moodboard.furniture_suggestions && moodboard.furniture_suggestions.length > 0 && (
              <div className="bg-white border border-gray-200 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-800 mb-3">Furniture Suggestions</h4>
                <div className="grid md:grid-cols-2 gap-3">
                  {moodboard.furniture_suggestions.map((item, index) => (
                    <div key={index} className="flex items-center p-3 bg-gray-50 rounded-lg">
                      <span className="text-gray-700">{item}</span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Decorative Accents */}
            {moodboard.decorative_accents && moodboard.decorative_accents.length > 0 && (
              <div className="bg-white border border-gray-200 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-800 mb-3">Decorative Accents</h4>
                <div className="flex flex-wrap gap-2">
                  {moodboard.decorative_accents.map((accent, index) => (
                    <span key={index} className="px-3 py-1 bg-purple-100 text-purple-700 rounded-full text-sm">
                      {accent}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        ) : (
          <div className="text-center py-12 text-gray-400">
            <Palette className="w-16 h-16 mx-auto mb-4 opacity-50" />
            <p>Your mood board will appear here</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default MoodBoard;