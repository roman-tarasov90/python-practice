import json

def validate_result(value) -> bool:
    return isinstance(value, (int, type(None), float)) and not isinstance(value, bool)


def validate_message(value) -> bool:
    return isinstance(value, str)


def parse_response(response: str):
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return None


def validate_response(response: str):
    data = parse_response(response)
    keys = ["success", "result", "message"]
    if not isinstance(data, dict):
        raise ValueError("Неверный тип данных ответа")
    
    if not all(k in data for k in keys):
        raise ValueError("Ответ содержит не все ключи")
    
    if not type(data["success"]) == bool:
        raise ValueError("Неверный тип данных значения ключа success")
    
    if not validate_result(data["result"]):
        raise ValueError("Неверный формат результата")
    
    if not validate_message(data["message"]):
        raise ValueError("Сообщение не текстовое")

    if data["success"] is True and data["result"] is None:
        raise ValueError("Успешный ответ не может существовать при отсутствующем результате")

    if data["success"] is False and data["result"] is not None:
        raise ValueError("Успешный результат не может существовать при неуспешном ответе")
