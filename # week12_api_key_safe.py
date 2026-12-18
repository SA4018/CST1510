# week12_api_key_safe.py
# learnt the hard way never to hard code keys in the file!
import os

# optional key - feature just skips if there isn't one
def optional_key():
    return os.environ.get("AI_API_KEY")

# required key - throws an error if it's missing
def require_key():
    key = os.environ.get("AI_API_KEY")
    if key is None:
        raise RuntimeError("AI_API_KEY is not set.")
    return key

def get_ai_summary(text):
    api_key = optional_key()
    if api_key is None:
        return None
    return f"(real summary for: {text[:20]}...)"

def render_report(records):
    print(f"Checked {len(records)} records.")
    summary = get_ai_summary(str(records))
    print(summary if summary else "(AI summary skipped - no key set)")

render_report(["srv-01: OK", "srv-02: OVER LIMIT"])
# week12_pytest_testing.py
# edge cases are where the bugs hide!
def status_of(open_issues, warning_at=50, limit=100):
    if open_issues >= limit:
        return "OVER LIMIT"
    elif open_issues >= warning_at:
        return "WARNING"
    else:
        return "OK"

# test functions always start with test_
def test_status_over_limit():
    assert status_of(150) == "OVER LIMIT"

def test_status_exactly_at_limit():
    assert status_of(100) == "OVER LIMIT"

def test_status_just_below_warning():
    assert status_of(49) == "OK"

test_status_over_limit()
test_status_exactly_at_limit()
test_status_just_below_warning()
print("all tests passed!")
# week12_fake_client_mock.py
# mocking means we can test without a real API call!
from unittest.mock import MagicMock

def ask(client, messages, user_text):
    messages.append({"role": "user", "content": user_text})
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply

def test_ask_returns_mocked_reply():
    client = MagicMock()
    client.chat.completions.create.return_value.choices = [MagicMock(message=MagicMock(content="4"))]
    assert ask(client, [], "2+2?") == "4"

test_ask_returns_mocked_reply()
print("passed, no real API call!")