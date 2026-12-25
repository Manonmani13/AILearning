import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
text ="ChatGPT is powerful"
tokens=enc.encode(text)

print(tokens)


