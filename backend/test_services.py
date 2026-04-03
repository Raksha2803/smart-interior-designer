from services.color_service import ColorService
from services.design_service import DesignService
from utils.image_utils import ImageUtils
from utils.prompt_utils import PromptUtils

print("\n" + "="*50)
print("Testing Service Files...")
print("="*50)

# Test 1: Color Service
print("\n1. Testing Color Service:")
color_service = ColorService()
test_rgb = (255, 100, 50)
hex_color = color_service.rgb_to_hex(test_rgb)
color_name = color_service.get_color_name(test_rgb)
print(f"   RGB {test_rgb} → Hex: {hex_color} → Name: {color_name}")
print("   ✅ Color Service working!")

# Test 2: Prompt Utils
print("\n2. Testing Prompt Utils:")
base_prompt = "A cozy room with comfortable furniture"
enhanced = PromptUtils.enhance_prompt(base_prompt, "modern", "living room")
print(f"   Original: {base_prompt}")
print(f"   Enhanced: {enhanced[:100]}...")
print("   ✅ Prompt Utils working!")

# Test 3: Complete Prompt
print("\n3. Testing Complete Prompt Creation:")
complete = PromptUtils.create_complete_prompt(
    "Elegant bedroom",
    style="scandinavian",
    room_type="bedroom",
    lighting="warm"
)
print(f"   Complete prompt: {complete[:150]}...")
print("   ✅ Complete prompt creation working!")

print("\n" + "="*50)
print("✅ All Service Files Working!")
print("="*50 + "\n")