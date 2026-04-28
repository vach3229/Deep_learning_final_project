import os
import glob
from openai import OpenAI


def get_client():
    return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def build_vector_store(pdf_folder: str) -> str | None:
    client = get_client()
    pdf_files = glob.glob(os.path.join(pdf_folder, "*.pdf"))

    if not pdf_files:
        return None

    vector_store = client.vector_stores.create(name="company-policies")
    file_streams = [open(f, "rb") for f in pdf_files]

    client.vector_stores.file_batches.upload_and_poll(
        vector_store_id=vector_store.id,
        files=file_streams,
    )

    for f in file_streams:
        f.close()

    return vector_store.id


def query_policies(question: str, vector_store_id: str, extra_context: str = "") -> str:
    client = get_client()

    instructions = """
    You are a professional HR policy assistant for a company.
    Answer questions ONLY using information found in the provided company policy documents.
    If the answer is not in the documents, say so clearly.
    If additional context about a workplace situation is provided, incorporate it into your analysis.
    Always cite which policy document your answer comes from.
    Format your response as a clear, professional policy guidance statement.
    """

    user_input = question
    if extra_context:
        user_input = f"Workplace situation observed: {extra_context}\n\nQuestion: {question}"

    response = client.responses.create(
        model="gpt-4o",
        instructions=instructions,
        input=user_input,
        tools=[
            {
                "type": "file_search",
                "vector_store_ids": [vector_store_id],
            }
        ],
    )

    return response.output_text
