import os
from openai import OpenAI


def generate_formal_response(policy_answer: str, question: str, image_context: str = "") -> str:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    context_block = ""
    if image_context:
        context_block = f"\nWorkplace image analysis: {image_context}\n"

    prompt = f"""
    You are an HR communications specialist.
    Based on the following policy guidance, write a formal, professional response
    that could be sent to an employee who asked this question.

    Employee question: {question}
    {context_block}
    Policy guidance: {policy_answer}

    Write a concise, professional email-style response (3-5 sentences).
    Start with "Dear Employee," and end with "HR Department".
    Do not add information beyond what is in the policy guidance.
    """

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
        temperature=0.3,
    )

    return response.choices[0].message.content
