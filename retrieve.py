from pathlib import Path
notes = Path("notes.txt")
if not notes.exists():
 notes.write_text("Python automates reports.\n"
"C# builds .NET desktop applications.\n"
"Ollama runs supported LLMs locally.\n",
encoding="utf-8")
question = input("Question: ").lower()
words = set(question.split())
paragraphs = notes.read_text(encoding="utf-8").splitlines()
ranked = sorted(paragraphs, key=lambda line:
len(words & set(line.lower().split())), reverse=True)
print("Top source:", ranked[0] if ranked else "No notes")

