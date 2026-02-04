# Demo script showing how to interact with the Todo Chatbot API
import requests
import json

BASE_URL = "http://localhost:8000"

def demo_interactions():
    print("Todo Chatbot API Demo")
    print("=" * 50)
    
    print("\n1. Checking API status:")
    response = requests.get(f"{BASE_URL}/")
    print(json.dumps(response.json(), indent=2))
    
    print("\n2. Health check:")
    response = requests.get(f"{BASE_URL}/health")
    print(json.dumps(response.json(), indent=2))
    
    print("\n3. API Information:")
    response = requests.get(f"{BASE_URL}/api/info")
    print(json.dumps(response.json(), indent=2))
    
    print("\n4. Example chat interactions (would work with proper OpenAI setup):")
    examples = [
        "Add a task to buy groceries",
        "List my tasks",
        "Mark task 1 as complete",
        "Delete my first task",
        "Update task 2 to 'buy milk and bread'"
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"   {i}. User: \"{example}\"")
    
    print("\n5. API Documentation:")
    print(f"   Visit http://localhost:8000/docs for interactive API documentation")
    
    print("\n6. How to use the API:")
    print("   POST to /api/{user_id}/chat with JSON payload:")
    print("   {")
    print("     \"message\": \"your natural language command\",")
    print("     \"conversation_id\": optional_existing_conversation_id")
    print("   }")
    
    print("\nDemo completed! The Todo Chatbot API is running and ready to use.")

if __name__ == "__main__":
    demo_interactions()