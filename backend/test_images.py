from models.sd_handler import HuggingFaceSDHandler
from config import Config
import os

print("Testing FREE Image Generation...")
print("=" * 50)

# Create handler
handler = HuggingFaceSDHandler(Config.HUGGINGFACE_API_KEY)

# Create outputs folder
os.makedirs("outputs", exist_ok=True)

# Test text-to-image
print("\nGenerating test image...")
try:
    handler.text_to_image(
        prompt="A modern cozy living room with warm lighting, comfortable sofa, and plants",
        output_path="outputs/test_room.png"
    )
    print("✅ Image generated successfully!")
    print("📁 Check: backend/outputs/test_room.png")
except Exception as e:
    print(f"❌ Error: {e}")

print("=" * 50)