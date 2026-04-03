import React, { useState } from 'react';
import { Upload, RefreshCw, Loader, Download } from 'lucide-react';
import { designAPI } from '../services/api';

function ImageRedesign() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [style, setStyle] = useState('modern');
  const [additionalPrompt, setAdditionalPrompt] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const styles = [
    'modern', 'traditional', 'industrial', 'scandinavian',
    'bohemian', 'minimalist', 'rustic', 'mid-century'
  ];

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      setSelectedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => setPreview(reader.result);
      reader.readAsDataURL(file);
      setResult(null);
    }
  };

  const handleRedesign = async () => {
    if (!selectedFile) {
      alert('Please upload a room photo!');
      return;
    }

    setLoading(true);
    try {
      const response = await designAPI.redesignRoom(selectedFile, style, additionalPrompt);
      setResult(response);
    } catch (error) {
      alert('Error redesigning room: ' + error.message);
      console.error('Redesign error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">
          Redesign Your Room
        </h2>
        <p className="text-gray-600">
          Upload a photo of your room and transform it with AI 
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Upload Section */}
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Upload Room Photo
            </label>
            <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-indigo-500 transition-colors cursor-pointer">
              <input
                type="file"
                accept="image/*"
                onChange={handleFileSelect}
                className="hidden"
                id="file-upload"
              />
              <label htmlFor="file-upload" className="cursor-pointer">
                {preview ? (
                  <img src={preview} alt="Preview" className="max-h-64 mx-auto rounded-lg" />
                ) : (
                  <div>
                    <Upload className="w-12 h-12 text-gray-400 mx-auto mb-4" />
                    <p className="text-gray-600">Click to upload or drag and drop</p>
                    <p className="text-sm text-gray-500 mt-2">PNG, JPG up to 10MB</p>
                  </div>
                )}
              </label>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Target Style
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

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Additional Preferences (Optional)
            </label>
            <textarea
              value={additionalPrompt}
              onChange={(e) => setAdditionalPrompt(e.target.value)}
              placeholder="E.g., Add more plants, brighter colors, keep the furniture layout..."
              className="w-full h-24 border border-gray-300 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>

          <button
            onClick={handleRedesign}
            disabled={loading || !selectedFile}
            className="w-full py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
          >
            {loading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Redesigning... (30-60 sec)</span>
              </>
            ) : (
              <>
                <RefreshCw className="w-5 h-5" />
                <span>Redesign Room </span>
              </>
            )}
          </button>

          {result?.original_analysis && (
            <div className="mt-4 p-4 bg-gray-50 rounded-lg">
              <p className="text-sm font-medium text-gray-700 mb-2">AI Analysis:</p>
              <p className="text-sm text-gray-600 whitespace-pre-wrap">{result.original_analysis}</p>
            </div>
          )}
        </div>

        {/* Result Section */}
        <div className="bg-gray-50 rounded-lg p-6 flex items-center justify-center min-h-[400px]">
          {loading ? (
            <div className="text-center">
              <Loader className="w-12 h-12 text-indigo-500 animate-spin mx-auto mb-4" />
              <p className="text-gray-600">Redesigning your room...</p>
              <p className="text-sm text-gray-500 mt-2">This may take 30-60 seconds</p>
              <p className="text-xs text-gray-400 mt-1">Powered by Hugging Face </p>
            </div>
          ) : result ? (
            <div className="w-full">
              <img
                src={result.image_url}
                alt="Redesigned room"
                className="w-full rounded-lg shadow-lg"
              />
              <button
                onClick={() => window.open(result.image_url, '_blank')}
                className="mt-4 w-full py-2 bg-gray-800 text-white rounded-lg hover:bg-gray-700 transition-colors flex items-center justify-center space-x-2"
              >
                <Download className="w-4 h-4" />
                <span>Download Redesign</span>
              </button>
            </div>
          ) : (
            <div className="text-center text-gray-400">
              <RefreshCw className="w-16 h-16 mx-auto mb-4 opacity-50" />
              <p>Your redesigned room will appear here</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default ImageRedesign;