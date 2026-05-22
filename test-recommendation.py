import requests

# Test the recommendation endpoint
url = "http://localhost:8001/test-recommendation"

print("Testing recommendation endpoint...")
print("=" * 50)

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print("✅ SUCCESS! Recommendation endpoint is working!")
        print("\nRecommendation received:")
        print("-" * 50)
        print(data.get('recommendation', 'No recommendation found'))
        print("-" * 50)
    else:
        print(f"❌ Error: Status code {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ Error connecting to server: {e}")
    print("\nMake sure:")
    print("1. Your server is running on port 8001")
    print("2. Run this from the same machine or adjust the URL")

print("\n" + "=" * 50)
print("If you see a recommendation above, your backend is working!")
print("Now test with an actual image upload from your React Native app.")