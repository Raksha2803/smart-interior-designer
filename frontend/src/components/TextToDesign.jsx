import React, { useState } from 'react';
import { Sparkles, Download, Loader } from 'lucide-react';
import { designAPI } from '../services/api';

function TextToDesign() {
  const [prompt, setPrompt] = useState('');
  const [style, setStyle] = useState('modern');
  const [roomType, setRoomType] = useState('living room');
  const [generatedImage, setGeneratedImage] = useState(null);
  const [enhancedPrompt, setEnhancedPrompt] = useState('');
  const [loading, setLoading] = useState(false);

  const styles = [
    'modern', 'traditional', 'industrial', 'scandinavian',
    'bohemian', 'minimalist', 'rustic', 'mid-century',
    'coastal', 'art-deco'
  ];

  const roomTypes = [
    'living room', 'bedroom', 'kitchen', 'bathroom',
    'dining room', 'home office', 'nursery'
  ];

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      alert('Please enter a description!');
      return;
    }

    setLoading(true);
    setGeneratedImage(null);

    try {
      const response = await designAPI.generateDesign(prompt, style, roomType);
      setGeneratedImage(response.image_url);
      setEnhancedPrompt(response.enhanced_prompt);
    } catch (error) {
      alert('Error generating design: ' + error.message);
      console.error('Generation error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">
          Generate Design from Text
        </h2>
        <p className="text-gray-600">
          Describe your dream space and let AI bring it to life 
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Input Section */}
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Describe Your Design
            </label>
            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="E.g., A cozy living room with large windows, natural light, comfortable sofa, plants, and warm wooden accents..."
              className="w-full h-32 border border-gray-300 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>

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
            disabled={loading || !prompt.trim()}
            className="w-full py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
          >
            {loading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Generating... (30-60 sec)</span>
              </>
            ) : (
              <>
                <Sparkles className="w-5 h-5" />
                <span>Generate Design </span>
              </>
            )}
          </button>

          {enhancedPrompt && (
            <div className="mt-4 p-4 bg-gray-50 rounded-lg">
              <p className="text-sm font-medium text-gray-700 mb-2">Enhanced Prompt:</p>
              <p className="text-sm text-gray-600">{enhancedPrompt}</p>
            </div>
          )}
        </div>

        {/* Output Section */}
        <div className="bg-gray-50 rounded-lg p-6 flex items-center justify-center min-h-[400px]">
          {loading ? (
            <div className="text-center">
              <Loader className="w-12 h-12 text-indigo-500 animate-spin mx-auto mb-4" />
              <p className="text-gray-600">Creating your design...</p>
              <p className="text-sm text-gray-500 mt-2">This may take 30-60 seconds</p>
              <p className="text-xs text-gray-400 mt-1">Powered by Hugging Face </p>
            </div>
          ) : generatedImage ? (
            <div className="w-full">
              <img
                src={generatedImage}
                alt="Generated design"
                className="w-full rounded-lg shadow-lg"
              />
              <button
                onClick={() => window.open(generatedImage, '_blank')}
                className="mt-4 w-full py-2 bg-gray-800 text-white rounded-lg hover:bg-gray-700 transition-colors flex items-center justify-center space-x-2"
              >
                <Download className="w-4 h-4" />
                <span>Download Image</span>
              </button>
            </div>
          ) : (
            <div className="text-center text-gray-400">
              <Sparkles className="w-16 h-16 mx-auto mb-4 opacity-50" />
              <p>Your generated design will appear here</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default TextToDesign;