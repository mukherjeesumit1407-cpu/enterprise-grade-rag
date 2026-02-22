import boto3

client = boto3.client("bedrock-runtime")


PROMPT = """
You are an enterprise assistant.

Answer ONLY using the provided context.

Context:
{context}

Question:
{question}
"""


async def generate_answer(question, context):

    prompt = PROMPT.format(
        context=context,
        question=question
    )

    response = client.invoke_model(
        modelId="anthropic.claude-v2",
        body=prompt
    )

    return response["body"].read().decode()