from unittest.mock import Mock, ANY
from llm_practice import ask_ai
from openai import OpenAI
import json
import pytest

with open("response_schema.json", "r", encoding="utf-8") as f:
    schema = json.load(f)

fake_client = Mock(spec=OpenAI)

fake_client.responses.create.return_value.output_text = (
    '{"success": true, "result": 10, "message": "5 + 5 = 10"}'
)

assert ask_ai(fake_client, "Сколько будет 5 + 5?") == {
    "success": True,
    "result": 10,
    "message": "5 + 5 = 10",
}

fake_client.responses.create.assert_called_once_with(
    model="gpt-5-mini",
    instructions=ANY,
    input="Сколько будет 5 + 5?",
    text={
        "format": {
            "type": "json_schema",
            "name": "response_card",
            "schema": schema,
            "strict": True,
        }
    },
)

def test_bad_client():
    bad_client = Mock(spec=OpenAI)
    bad_client.responses.create.return_value.output_text = (
        '{"success": true, "result": null, "message": "OK"}'
    )
    
    with pytest.raises(ValueError, match="результате"):
        ask_ai(bad_client, "Сколько лепестков у банана?")
            