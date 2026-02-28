import ollama

def ask(prompt):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {"role": "system", "content": "You are a helpful assistant.You only answer in french."},
            {"role": "user", "content": prompt},
            ]
    )
    return response["message"]["content"]

# --- Zero Shot ---
print("--- Zero Shot ---")
zero_shot_prompt = """
A pencil costs $3.
How much do 7 pencils cost?
"""
print(ask(zero_shot_prompt))

# --- One Shot ---
print("\n--- One Shot ---")
one_shot_prompt = """
Solve the math problem.

Example:
A notebook costs $5.
If you buy 4 notebooks:
5 × 4 = $20

Now solve this:
A pencil costs $3.
If you buy 7 pencils:
"""
print(ask(one_shot_prompt))

# --- Few Shot ---
print("\n--- Few Shot ---")
few_shot_prompt = """
Solve the following problems.

Problem:
An apple costs $2.
If you buy 5 apples:
2 × 5 = $10

Problem:
A pen costs $4.
If you buy 3 pens:
4 × 3 = $12

Problem:
A pencil costs $3.
If you buy 7 pencils:
"""
print(ask(few_shot_prompt))

# --- Zero Shot Chain Of Thought ---
print("\n--- Zero Shot Chain Of Thought ---")
cot_prompt = """
A pencil costs $3.
How much do 7 pencils cost?

Explain your reasoning step by step.
"""
print(ask(cot_prompt))