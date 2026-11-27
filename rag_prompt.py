from pathlib import Path
context = Path("notes.txt").read_text(encoding="utf-8")
question = "Which language is used for .NET desktop apps?"
prompt = ("Answer only from the evidence below. "
"If unsupported, say you do not know.\n"
f"Evidence:\n{context}\nQuestion: {question}")
print(prompt)

