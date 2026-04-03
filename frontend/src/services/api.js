import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chatAPI = {
  sendMessage: async (message, history = []) => {
    const response = await api.post('/chat', {
      message,
      conversation_history: history
    });
    return response.data;
  }
};

export const designAPI = {
  generateDesign: async (prompt, style, roomType) => {
    const response = await api.post('/generate-design', {
      prompt,
      style,
      room_type: roomType
    });
    return response.data;
  },

  // ❌ Removed redesignRoom() — redesign feature deleted

  generateMoodboard: async (preferences) => {
    const response = await api.post('/generate-moodboard', {
      message: preferences
    });
    return response.data;
  },

  extractColors: async (file) => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post('/extract-colors', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  // Furniture suggestion — correct JSON POST
  suggestFurniture: async (roomType, dimensions, style) => {
    const data = {
      room_type: roomType,
      dimensions: dimensions,
      style: style,
    };

    const response = await api.post('/furniture-arrangement', data);
    return response.data;
  }
};

export default api;
