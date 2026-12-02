import unittest
from unittest.mock import Mock, patch

import requests

from ai import GeminiAPIError, generate_reply


class GeminiClientTests(unittest.TestCase):
    @patch("ai.requests.post")
    def test_sends_conversation_and_returns_answer(self, post):
        response = Mock(ok=True, status_code=200)
        response.json.return_value = {
            "candidates": [{"content": {"parts": [{"text": "Coordinate the model origins first."}]}}]
        }
        post.return_value = response

        result = generate_reply(
            [
                {"role": "user", "content": "How do I coordinate Revit and MEP?"},
                {"role": "assistant", "content": "Start with a shared coordinate plan."},
                {"role": "user", "content": "What about model origins?"},
            ],
            "test-key",
        )

        self.assertEqual(result, "Coordinate the model origins first.")
        args, kwargs = post.call_args
        self.assertIn(":generateContent", args[0])
        self.assertEqual(kwargs["headers"]["x-goog-api-key"], "test-key")
        self.assertEqual(
            [turn["role"] for turn in kwargs["json"]["contents"]],
            ["user", "model", "user"],
        )
        self.assertIn("AutoCAD", kwargs["json"]["systemInstruction"]["parts"][0]["text"])

    @patch("ai.requests.post")
    def test_only_sends_latest_twelve_messages(self, post):
        response = Mock(ok=True, status_code=200)
        response.json.return_value = {"candidates": [{"content": {"parts": [{"text": "Answer"}]}}]}
        post.return_value = response
        messages = [{"role": "user", "content": str(i)} for i in range(15)]

        generate_reply(messages, "test-key")

        sent = post.call_args.kwargs["json"]["contents"]
        self.assertEqual(len(sent), 12)
        self.assertEqual(sent[0]["parts"][0]["text"], "3")

    @patch("ai.requests.post")
    def test_reports_quota_and_network_errors(self, post):
        post.return_value = Mock(ok=False, status_code=429)
        with self.assertRaisesRegex(GeminiAPIError, "free-tier quota"):
            generate_reply([{"role": "user", "content": "Question"}], "test-key")

        post.side_effect = requests.ConnectionError("offline")
        with self.assertRaisesRegex(GeminiAPIError, "Could not reach Gemini"):
            generate_reply([{"role": "user", "content": "Question"}], "test-key")

    def test_missing_key_is_an_error_not_a_mock_answer(self):
        with self.assertRaisesRegex(GeminiAPIError, "GEMINI_API_KEY"):
            generate_reply([{"role": "user", "content": "Question"}], "")


if __name__ == "__main__":
    unittest.main()
