from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3
)

message = HumanMessage(
    content=(
        "Write a short professional email requesting leave tomorrow "
        "because I am unwell. Include a subject."
    )
)

try:
    response = llm.invoke([message])

    print("\n--- AI EMAIL ASSISTANT TEST ---\n")
    print(response.content)
    print("\n--- TEST COMPLETED SUCCESSFULLY ---")

except Exception as error:
    print("Something went wrong:")
    print(error)