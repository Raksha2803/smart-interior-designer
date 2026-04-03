import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys (both FREE!)
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")
    
    # Server Settings
    HOST = "0.0.0.0"
    PORT = 8000
    UPLOAD_FOLDER = "uploads"
    OUTPUT_FOLDER = "outputs"
    
    # Image Settings
    MAX_IMAGE_SIZE = 1024
    DEFAULT_IMAGE_WIDTH = 768
    DEFAULT_IMAGE_HEIGHT = 768