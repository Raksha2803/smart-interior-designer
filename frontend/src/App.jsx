import React, { useState } from 'react';
import { Sparkles, Image, Palette, Layout } from 'lucide-react';
import ChatInterface from './components/ChatInterface';
import TextToDesign from './components/TextToDesign';
// ❌ Removed ImageRedesign
import MoodBoard from './components/MoodBoard';
import FurnitureArrangement from './components/FurnitureArrangement';

function App() {
  const [activeTab, setActiveTab] = useState('chat');

  const tabs = [
    { id: 'chat', name: 'Chat Assistant', icon: Sparkles },
    { id: 'generate', name: 'Generate Design', icon: Image },
    // ❌ Removed redesign tab
    { id: 'moodboard', name: 'Mood Board', icon: Palette },
    { id: 'furniture', name: 'Furniture Layout', icon: Layout }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-purple-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-gradient-to-r from-indigo-500 to-purple-600 p-2 rounded-lg">
                <Sparkles className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                  Smart Interior Designer
                </h1>
                <p className="text-sm text-gray-600">AI-Powered Design Studio</p>
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation Tabs */}
      <nav className="bg-white border-b border-gray-200 sticky top-0 z-10 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex space-x-1 overflow-x-auto py-2">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-lg font-medium transition-all whitespace-nowrap ${
                    activeTab === tab.id
                      ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-md'
                      : 'text-gray-600 hover:bg-gray-100'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{tab.name}</span>
                </button>
              );
            })}
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-white rounded-xl shadow-lg overflow-hidden min-h-[600px]">
          {activeTab === 'chat' && <ChatInterface />}
          {activeTab === 'generate' && <TextToDesign />}
          {/* ❌ Removed redesign component */}
          {activeTab === 'moodboard' && <MoodBoard />}
          {activeTab === 'furniture' && <FurnitureArrangement />}
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-gray-600 text-sm">
            Powered by Gemini AI & Hugging Face 
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
