"""Edit this file. Use only Python's standard library and the supplied ask function.
The reviewer may pass different documents and questions. Never read the test CSV here.
"""

def answer(question: str, docs: str, ask) -> str:
    """Return one reply. You may call ask(prompt) up to three times in total."""
    # Call 1: examine the evidence before replying.
    notes = ask(
        "Check a customer question against the policies. Use only the policies.\n"
        "1. List every policy that could affect the answer.\n"
        "2. First deduce what follows from the question (for example, an order "
        "is always placed before it is delivered). Then list only missing facts "
        "that cannot be deduced and would change the answer.\n"
        "3. Work out dates, discounts and totals step by step.\n"
        "4. Compare the customer's value with EACH policy's limit separately, "
        "writing the value, the limit and whether it is met.\n"
        "5. If two policies give different outcomes, that is a conflict. A newer "
        "or specific rule that clearly replaces a general one is not.\n\n"
        f"Policies:\n{docs}\n\nQuestion: {question}"
    )
    # Call 2: write the reply, double-checking the notes.
    return ask(
        "Write a short reply to the customer using only the policies. "
        "Redo every number comparison yourself and silently correct any mistakes "
        "in the notes. Output only the reply, with no mention of notes or "
        "corrections.\n"
        "- If policies conflict for this case, state both and say the shop must "
        "confirm. Do not pick one.\n"
        "- If a fact that cannot be deduced would change the answer, ask for it.\n"
        "- Otherwise answer directly, with the actual date or amount and any "
        "conditions.\n\n"
        f"Policies:\n{docs}\n\nQuestion: {question}\n\nNotes:\n{notes}"
    )