import os
import json
from openai import OpenAI


def ask_ai(client: OpenAI, prompt: str, model: str = "gpt-5-mini") -> dict:
    response = client.responses.create(
        model=model,
        instructions="""Ты помощник по арифметике.
        Отвечай только на вопросы по арифметике.
        Если вопрос не относится к арифметике, вежливо откажись.
        Возвращай только структурированные ответы в формате JSON с полями: 
        success — успешность выполнения задачи
        result — числовой результат или null
        message — текстовое пояснение""",
        input=prompt,
    )

    answer = json.loads(response.output_text)

    if not isinstance(answer, dict):
        raise ValueError("Не верный тип данных")

    if not set(["success", "result", "message"]).issubset(answer):
        raise ValueError("Не верные ключи данных ответа")

    if not isinstance(answer["success"], bool):
        raise ValueError("Не верный тип значения ключа success ответа")

    return answer


if __name__ == "__main__":
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("Не найден OPENAI_API_KEY")

    client = OpenAI(api_key=api_key, timeout=15.0)

    answer = ask_ai(client, "Сколько будет 5 + 5?")

    print(type(answer))
    print(answer["success"])
    print(answer["result"])
    print(answer["message"])
