def generate_prompt(question: str, context: str, error_message: str = "") -> str:
    error_hint = f"\nPrevious attempt failed: {error_message}\nFix the query." if error_message else ""
    return f"""You are answering a user question based on the given context. User question: {question} 
            {error_hint}
            Use this as the context: {context}
            """