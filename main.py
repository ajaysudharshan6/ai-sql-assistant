import ollama

print("AI SQL Assistant (type exit to quit)\n")

schema = """
Table: sales
Columns:
customer
product
revenue
date
"""

while True:
    question = input("Ask your SQL question: ")

    if question.lower() == "exit":
        break

    prompt = f"""
You are a SQL expert.

Database schema:
{schema}

Convert the user question into SQL.

Question:
{question}

SQL:
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    print("\nGenerated SQL:\n")
    print(response["message"]["content"])
