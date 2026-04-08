import requests
import json

def ask_ai(prompt):
    url ="http://localhost:11434/api/generate"
    data = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(url,json=data,timeout=30)
        response.raise_for_status()
        result = response.json()
        return result["response"]
    except Exception as e:
        return f"出错: {e}"
    
if __name__ == "__main__":
    question = input("你问:")
    answer = ask_ai(question)
    print(f"AI说: {answer}")

import requests
import json
url = "http://localhost:11434/api/generate"
payload = {
    "model":"qwen2.5:3b",
    "prompt":"你好,请用中文介绍一下自己",
    "stream": False
}
response = requests.post(url,json=payload)
if response.status_code == 200:
    result = response.json()
    print("AI 回答:",result["response"])
else:
    print("请求失败，状态码:",response.status_code)



