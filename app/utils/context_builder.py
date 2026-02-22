def build_context(docs):

    context = []

    for d in docs:

        block = f"""
Source: {d['metadata'].get('source')}
Text:
{d['text']}
"""

        context.append(block)

    return "\n\n".join(context)