
### **scripts/bluesky_api/login.py**
```python
import requests, json, os

def get_bsky_token(username, password):
    url = "https://bsky.social/xrpc/com.atproto.server.createSession"
    r = requests.post(url, json={"identifier": username, "password": password})
    if r.status_code == 200:
        data = r.json()
        with open("token.json", "w") as f:
            json.dump(data, f, indent=2)
        print("✅ Token OK")
        return data["accessJwt"]
    print(f"❌ {r.status_code}: {r.text}")
    return None

if __name__ == "__main__":
    get_bsky_token("TON_EMAIL", "TON_MDP")
