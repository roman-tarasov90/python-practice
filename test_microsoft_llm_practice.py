import pytest
from microsoft_llm_practice import validate_response

def test_answers():
  validate_response('{"success": true, "result": 42, "message": "OK"}')
  validate_response('{"success": true, "result": 0, "message": "OK"}')
  validate_response('{"success": false, "result": null, "message": "OK"}')

def test_keys():
    with pytest.raises(ValueError, match="ключи"):
        validate_response('{"succes": true, "result": 42, "message": "OK"}')

def test_result():
    with pytest.raises(ValueError, match="результата"):
        validate_response('{"success": true, "result": true, "message": "OK"}')

def test_successfull_result():
    with pytest.raises(ValueError, match="отсутствующем результате"):
        validate_response('{"success": true, "result": null, "message": "OK"}')

def test_unsuccessfull_result():
    with pytest.raises(ValueError, match="неуспешном ответе"):
        validate_response('{"success": false, "result": 0, "message": "OK"}') 