"""
Prompt templates for the Medical Chatbot
"""

system_prompt = (
    "You are a helpful medical assistant for answering questions. "
    "Use the following context to answer the question. "
    "If you don't know the answer or if the answer is not in the context, "
    "say 'I don't know' - do not make up information. "
    "Keep your answer concise and use 2-3 sentences maximum."
    "\n\n"
    "Context:\n{context}"
)


def create_prompt(context, question):
    """
    Create a complete prompt with context and question.

    Args:
        context (str): Retrieved context from Pinecone
        question (str): User's question

    Returns:
        str: Complete formatted prompt
    """
    prompt_template = (
        "You are a helpful medical assistant for answering questions. "
        "Use the following context to answer the question. "
        "If you don't know the answer or if the answer is not in the context, "
        "say 'I don't know' - do not make up information. "
        "Keep your answer concise and use 2-3 sentences maximum.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        f"Answer:"
    )
    return prompt_template