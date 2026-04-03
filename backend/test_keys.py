from config import Config

print("Testing API Keys...")
print("=" * 50)

# Test Gemini Key
if Config.GEMINI_API_KEY and Config.GEMINI_API_KEY != "your_gemini_key_here":
    print("✅ Gemini API Key loaded!")
    print(f"   Key preview: {Config.GEMINI_API_KEY[:20]}...")
else:
    print("❌ Gemini API Key missing!")

# Test Hugging Face Key
if Config.HUGGINGFACE_API_KEY and Config.HUGGINGFACE_API_KEY != "your_huggingface_key_here":
    print("✅ Hugging Face API Key loaded!")
    print(f"   Key preview: {Config.HUGGINGFACE_API_KEY[:20]}...")
else:
    print("❌ Hugging Face API Key missing!")

print("=" * 50)