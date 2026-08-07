from shared.llm import llm

response = llm.invoke("Reply with exactly one word: Connected")

print(response.content)