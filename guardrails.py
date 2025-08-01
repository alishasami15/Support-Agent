def output_guardrail(output: str) -> str:
    forbidden_words = ["sorry", "apologize", "regret"]
    for word in forbidden_words:
        output = output.replace(word, "[REMOVED]")
    return output