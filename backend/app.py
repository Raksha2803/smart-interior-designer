from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import uuid
from typing import Optional

from models.gemini_handler import GeminiHandler
from models.sd_handler import HuggingFaceSDHandler
from services.design_service import DesignService
from services.color_service import ColorService
from config import Config

# Create FastAPI app
app = FastAPI(
    title="Smart Interior Designer API",
    description="AI-powered interior design with Gemini AI and Hugging Face",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize AI handlers
print("\n" + "="*60)
print("🎨 Smart Interior Designer - Initializing...")
print("="*60)

try:
    print("📡 Connecting to Gemini AI...")
    gemini_handler = GeminiHandler(Config.GEMINI_API_KEY)
    print("✅ Gemini AI connected!")
    
    print("📡 Connecting to Hugging Face ...")
    sd_handler = HuggingFaceSDHandler(Config.HUGGINGFACE_API_KEY)
    print("✅ Hugging Face connected!")
    
    print("🔧 Initializing services...")
    design_service = DesignService(gemini_handler, sd_handler)
    color_service = ColorService()
    print("✅ All services ready!")
    
except Exception as e:
    print(f"❌ Initialization error: {e}")
    print("⚠️ Check your .env for correct API keys!")

print("="*60 + "\n")

# Create folders
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
os.makedirs(Config.OUTPUT_FOLDER, exist_ok=True)

# ========== MODELS ==========
class ChatRequest(BaseModel):
    message: str
    conversation_history: list = []

class TextToDesignRequest(BaseModel):
    prompt: str
    style: Optional[str] = "modern"
    room_type: Optional[str] = "living room"

class FurnitureArrangementRequest(BaseModel):
    room_type: str
    dimensions: str
    style: Optional[str] = "modern"

# ========== ENDPOINTS ==========

@app.get("/")
async def root():
    return {
        "message": "Smart Interior Designer API",
        "status": "running",
        "features": {
            "chat": "Interior design chat using Gemini",
            "image_generation": "Text-to-image using Hugging Face",
            "mood_boards": "Color palettes and design guides",
            "colors": "Extract color palette",
            "furniture": "Furniture arrangement"
        },
        "endpoints": {
            "chat": "/api/chat",
            "generate_design": "/api/generate-design",
            "moodboard": "/api/generate-moodboard",
            "colors": "/api/extract-colors",
            "furniture": "/api/furniture-arrangement"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "gemini_connected": Config.GEMINI_API_KEY is not None,
        "huggingface_connected": Config.HUGGINGFACE_API_KEY is not None
    }

@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        response = gemini_handler.chat(request.message, request.conversation_history)
        return {"response": response, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate-design")
async def generate_design(request: TextToDesignRequest):
    try:
        enhanced_prompt = gemini_handler.enhance_design_prompt(
            request.prompt, request.style, request.room_type
        )

        output_path = os.path.join(Config.OUTPUT_FOLDER, f"{uuid.uuid4()}.png")
        sd_handler.text_to_image(enhanced_prompt, output_path)

        return {
            "image_url": f"http://localhost:8000/api/images/{os.path.basename(output_path)}",
            "enhanced_prompt": enhanced_prompt,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate-moodboard")
async def generate_moodboard(request: ChatRequest):
    try:
        moodboard_data = gemini_handler.generate_moodboard(request.message)
        return {"moodboard": moodboard_data, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/extract-colors")
async def extract_colors(file: UploadFile = File(...)):
    try:
        input_path = os.path.join(Config.UPLOAD_FOLDER, f"{uuid.uuid4()}_{file.filename}")
        with open(input_path, "wb") as buffer:
            buffer.write(await file.read())

        colors = color_service.extract_palette(input_path)
        return {"colors": colors, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/furniture-arrangement")
async def suggest_furniture(request: FurnitureArrangementRequest):
    try:
        suggestions = gemini_handler.suggest_furniture_arrangement(
            request.room_type, request.dimensions, request.style
        )
        return {"suggestions": suggestions, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/images/{filename}")
async def get_image(filename: str):
    file_path = os.path.join(Config.OUTPUT_FOLDER, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="Image not found")

# Run server
if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting Smart Interior Designer Server...")
    uvicorn.run(app, host=Config.HOST, port=Config.PORT)
