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


def validate_response(response: str) -> bool:
    data = parse_response(response)
    keys = ["success", "result", "message"]
    if not isinstance(data, dict):
        return False
    
    if not all(k in data for k in keys):
        return False
    
    if not type(data["success"]) == bool:
        return False
    
    if not validate_result(data["result"]):
        return False
    
    if not validate_message(data["message"]):
        return False

    if data["success"] is True and data["result"] is None:
        return False

    if data["success"] is False and data["result"] is not None:
        return False

    return True

assert validate_response('{"success": true, "result": 42, "message": "OK"}') is True
assert validate_response('{"succes": true, "result": 42, "message": "OK"}') is False
assert validate_response('{"success": true, "result": true, "message": "OK"}') is False

assert validate_response('{"success": true, "result": 0, "message": "OK"}') is True
assert validate_response('{"success": true, "result": null, "message": "OK"}') is False
assert validate_response('{"success": false, "result": null, "message": "OK"}') is True
assert validate_response('{"success": false, "result": 0, "message": "OK"}') is False