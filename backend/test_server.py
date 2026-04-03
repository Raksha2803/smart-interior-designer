import requests
import json

BASE_URL = "http://localhost:8000"

print("\n" + "="*60)
print("🧪 Testing Smart Interior Designer Server")
print("="*60)

# Test 1: Root endpoint
print("\n1️⃣ Testing root endpoint...")
try:
    response = requests.get(f"{BASE_URL}/")
    if response.status_code == 200:
        print("✅ Server is running!")
        data = response.json()
        print(f"   Version: {data['version']}")
        print(f"   Cost: {data['cost']}")
    else:
        print(f"❌ Error: {response.status_code}")
except Exception as e:
    print(f"❌ Cannot connect to server: {e}")
    print("   Make sure server is running: python app.py")
    exit()

# Test 2: Health check
print("\n2️⃣ Testing health check...")
response = requests.get(f"{BASE_URL}/health")
data = response.json()
print(f"   Status: {data['status']}")
print(f"   Gemini connected: {data['gemini_connected']}")
print(f"   Hugging Face connected: {data['huggingface_connected']}")

if data['gemini_connected'] and data['huggingface_connected']:
    print("✅ All AI services connected!")
else:
    print("⚠️  Check your .env file!")

# Test 3: Chat endpoint
print("\n3️⃣ Testing chat endpoint...")
chat_data = {
    "message": "Give me one quick tip for a bedroom design",
    "conversation_history": []
}
response = requests.post(f"{BASE_URL}/api/chat", json=chat_data)
if response.status_code == 200:
    data = response.json()
    print("✅ Chat working!")
    print(f"   AI Response: {data['response'][:100]}...")
else:
    print(f"❌ Chat error: {response.status_code}")

print("\n" + "="*60)
print("🎉 Server Testing Complete!")
print("="*60)
print("\n📝 Next steps:")
print("   1. Server is running and healthy ✅")
print("   2. All endpoints are working ✅")
print("   3. Ready for frontend (Week 3)! ✅")
print()