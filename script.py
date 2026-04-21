import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_text(prompt: str, model: str = "qwen2.5:0.5b"):
    '''Эта функция отправляет запрос prompt указанной LLM через Ollama API и возвращает единый ответ модели.'''
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    #print("STATUS:", response.status_code)
    #print("BODY:", response.text)

    response.raise_for_status()

    data = response.json()
    return data["response"]


def generate_stream(prompt: str, model: str = "qwen2.5:0.5b"):
    '''Эта функция отправляет запрос prompt указанной LLM через Ollama API и печатает потоковый ответ модели.'''
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True
    }

    with requests.post(OLLAMA_URL, json=payload, stream=True) as response:
        response.raise_for_status()

        for line in response.iter_lines():
            if line:
                chunk = json.loads(line.decode("utf-8"))
                print(chunk.get("response", ""), end="", flush=True)


if __name__ == "__main__":
    prompt = input("Напишите ваш запрос\n")
    result = generate_text(prompt)
    print(result)
    #generate_stream(prompt)