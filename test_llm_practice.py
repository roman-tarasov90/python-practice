from unittest.mock import Mock
from llm_practice import ask_ai

fake_client = Mock()

fake_client.responses.create.return_value.output_text = "Киев"

assert ask_ai(fake_client, "Какая столица Украины?") == "Киев"
