from models.gemini_handler import GeminiHandler
from config import Config

print("Testing Gemini AI...")
print("=" * 50)

handler = GeminiHandler(Config.GEMINI_API_KEY)

# Test chat
print("\n1. Testing Chat:")
response = handler.chat("What are 3 quick tips for a cozy bedroom?")
print(response[:200] + "...")

# Test prompt enhancement
print("\n2. Testing Prompt Enhancement:")
enhanced = handler.enhance_design_prompt("cozy living room", "modern", "living room")
print(enhanced[:150] + "...")

print("\n=" * 50)
print("✅ Gemini is working!")
