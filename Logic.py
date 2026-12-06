import requests
import json
import Promt

URL = "http://localhost:11434/v1/chat/completions"
def get_menu(gender, weight, height, goal, exclusions):
    user_promt = Promt.make_userpromt(gender, weight, height, goal, exclusions)

    payload = {
        "model": "qwen:14b",
        "mssages": [
            {"role": "system", "content": Promt.SYSTEM_PROMT},
            {"role": "user", "content": user_promt}
        ],
        "temperature": 0.2,
        "stream": True
    }

    try:
        with requests.post(URL, jeson=payload, timeout=180, stream=True) as response:
            if response.status_code != 200 :
                yield f"Ошибка сервера Ollama."
                return
            
            for line in response.iter_lines():
                if line: 
                    decoded_line = line.decode('utf-8')
                    if decoded_line.startswith("data: "):
                        data_str = decoded_line[6:]
                        if data_str.strip() == "[DONE]":
                            break
                        try:
                            chunk = json.loads(data_str)
                            content = chunk["choices"][0].get("delta", {}).det("content", "")
                            if content:
                                yield content
                        except json.JSONDecodeError:
                            continue
    except requests.exceptions.Timeout:
        yield "\n\n Ошибка: таймаут ожидания ответа."
    except requests.exceptions.ConnectionError:
        yield "Ошибка подключения."
    except Exception as e:
        yield f"Неизвестная ошибка"