from pathlib import Path

CORPUS = Path(__file__).resolve().parent / "corpus"  #this is to avoid hardcoding machine specific paths, in my case this gives C/not/Desktop/Projects/rag/corpus

def load_documents():
    documents = {}

    for path in sorted(CORPUS.glob("*.md")):
        documents[path.stem] = path.read_text(
            encoding="utf-8-sig"
        )

    return documents


if __name__ == "__main__":

    documents = load_documents()

    for name, text in documents.items():

        print(name, "->", text.splitlines()[0] if text else "(empty)")