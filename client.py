from ollama import chat

response = chat(
    model="llama3.2",
    messages=[
        {
            "role":"user",
            "content":"hello jarvis"
        }
    ]
)

print(response["message"]["content"])