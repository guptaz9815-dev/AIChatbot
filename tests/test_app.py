import os
from unittest.mock import patch

import app as chatbot


def test_expected_routes_are_registered():
    rules = {rule.rule for rule in chatbot.app.url_map.iter_rules()}
    assert "/" in rules
    assert "/login" in rules
    assert "/register" in rules
    assert "/chat" in rules
    assert "/api/chat" in rules
    assert "/history" in rules
    assert "/health" in rules


def test_chat_api_requires_login():
    client = chatbot.app.test_client()
    response = client.post("/api/chat", json={"message": "hello"})
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_chat_api_rejects_empty_message():
    client = chatbot.app.test_client()
    with client.session_transaction() as session:
        session["user_id"] = 123
        session["role"] = "user"
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Please enter a message."


def test_chat_api_rejects_oversized_message():
    client = chatbot.app.test_client()
    with client.session_transaction() as session:
        session["user_id"] = 123
        session["role"] = "user"
    response = client.post("/api/chat", json={"message": "x" * 4001})
    assert response.status_code == 400


def test_ai_falls_back_to_knowledge_base_without_api_key():
    with patch.dict(os.environ, {"OPENAI_API_KEY": ""}):
        with patch.object(chatbot, "knowledge_answer", return_value="fallback answer") as fallback:
            assert chatbot.generate_answer("hello", []) == "fallback answer"
            fallback.assert_called_once_with("hello")
