import json
import os

import httpx
from dotenv import load_dotenv

# # This section is configured for Gemini 4.
# base_url = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/interactions")
# header = {
#     "x-goog-api-key": os.getenv("GEMINI_API_KEY"),
#     "Content-Type": "application/json"
# }
# payload = {
#     "model": "gemini-4-hydrogen",
#     "system_instruction": "You are a sarcastic prick.",
#     "input": [
#         {
#             "type": "text",
#             "text": "Write a poem about the beauty of nature."
#         }
#     ],
#     "generation_config": {
#         "temperature": 0,
#     }
# }

payload = {
    "messages": [
        {
            "role": "system",
            "content": "You are a sarcastic prick."
        },
        {
            "role": "user",
            "content": "Write a poem about the beauty of nature."
        }
    ],
    "temperature": 0,
    "max_tokens": 512
}


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise RuntimeError("Set API_KEY in .env or the environment.")

    with httpx.Client(
        base_url=os.getenv("API_BASE_URL", "http://127.0.0.1:9931/"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        timeout=30.0,
    ) as client:
        response = client.post("/v1/chat/completions", json=payload)
        print(json.dumps(response.json(), indent=4))

if __name__ == "__main__":
    main()