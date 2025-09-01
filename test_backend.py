import requests
import json

def test_outline_service():
    """测试大纲生成服务"""
    url = "http://localhost:10001"
    
    # 构造A2A请求
    payload = {
        "jsonrpc": "2.0",
        "method": "message/stream",
        "params": {
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": "The Future of Artificial Intelligence in Engineering"}],
                "messageId": "test-123",
                "kind": "message"
            }
        },
        "id": "test-request-123"
    }
    
    try:
        response = requests.post(url, 
                               json=payload, 
                               headers={"Content-Type": "application/json"},
                               timeout=30)
        print(f"Outline Service Status: {response.status_code}")
        print(f"Response: {response.text[:500]}...")
        return response.status_code == 200
    except Exception as e:
        print(f"Outline Service Error: {e}")
        return False

def test_slides_service():
    """测试PPT生成服务"""
    url = "http://localhost:10011"
    
    payload = {
        "jsonrpc": "2.0",
        "method": "message/stream", 
        "params": {
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": "Generate PPT for: AI in Engineering"}],
                "messageId": "test-456",
                "kind": "message"
            }
        },
        "id": "test-request-456"
    }
    
    try:
        response = requests.post(url,
                               json=payload,
                               headers={"Content-Type": "application/json"},
                               timeout=30)
        print(f"Slides Service Status: {response.status_code}")
        print(f"Response: {response.text[:500]}...")
        return response.status_code == 200
    except Exception as e:
        print(f"Slides Service Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing MultiAgentPPT Backend Services...")
    print("=" * 50)
    
    print("\n1. Testing Outline Service (port 10001):")
    outline_ok = test_outline_service()
    
    print("\n2. Testing Slides Service (port 10011):")
    slides_ok = test_slides_service()
    
    print("\n" + "=" * 50)
    print(f"Outline Service: {'✓ OK' if outline_ok else '✗ FAILED'}")
    print(f"Slides Service: {'✓ OK' if slides_ok else '✗ FAILED'}")