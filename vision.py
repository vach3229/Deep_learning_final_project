import base64
import os
from openai import OpenAI


def encode_image(image_bytes: bytes) -> str:
    return base64.standard_b64encode(image_bytes).decode("utf-8")


def analyze_image(image_bytes: bytes, question: str) -> str:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    image_b64 = encode_image(image_bytes)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        },
                    },
                    {
                        "type": "text",
                        "text": f"Describe what you see in this image in detail, focusing on anything relevant to workplace policies, safety, compliance, or HR matters. The user's question is: {question}",
                    },
                ],
            }
        ],
        max_tokens=500,
    )

    return response.choices[0].message.content
