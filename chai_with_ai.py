import requests
url ="http://localhost:11434/api/generate"
print("===AI 聊天助手 (输入 exit 退出) ===")
while True:
    user_input= input("\n你: ")
    if user_input.lower() == "exit":
        print("再见")
        break
    payload = {
        "model": "qwen2.5:3b",
        "prompt": user_input,
        "stream": False
    }

    try:
        response = requests.post(url,json=payload,timeout=30)
        if response.status_code == 200:
            result = response.json()
            print("AI:",result["response"])
        else:
            print("错误:", response.status_code)
    except Exception as e:
        print("请求异常:",e)

