# RAG from Scratch

A Python project that builds a retrieval-augmented generation (RAG) pipeline one stage at a time. The goal is to answer questions about field manuals and cite the passages that support each answer.

**Document ingestion is complete.** The loader reads Markdown files, preserves their source names, and prints a summary of the collection. Retrieval and answer generation are planned.

## Quick start

Use Python 3.10 or newer. The current version runs offline with the Python standard library. No packages or API keys are required.

```bash
git clone https://github.com/notSnehal/rag-from-scratch.git
cd rag-from-scratch
python rag.py
```

If you already have a local copy, run `python rag.py` from the project root.

### Example output

The repository includes a [fictional rover manual](corpus/rover.md). Running the loader with this single file produces the following report.

```text
==============================
DOCUMENT INGESTION REPORT
==============================

Document: rover
Word count: 123

Total documents loaded: 1
rover -> # Rover field manual
```

## How ingestion works

The [document loader](rag.py) looks for `.md` files directly inside [`corpus/`](corpus/) in filename order. It reads each file as UTF-8 and stores its full text under the filename without the extension. For example, `rover.md` becomes the key `rover`.

Keeping the source name alongside the text makes it possible to trace a passage back to its manual when retrieval is added.

### Try another document

Create `corpus/drone.md` with the following text and run `python rag.py` again.

```markdown
# Drone field manual

## Battery

The drone flies for 25 minutes in survey mode.
```

The report should now list `drone` and `rover`, with a total of two documents. Word counts include Markdown headings and count each whitespace-separated item.

Only add documents you have permission to share. Files in `corpus/` can be committed to Git.

## Roadmap

- [x] Load Markdown documents and report word counts and titles.
- [ ] Split manuals into passages while preserving source names and headings.
- [ ] Compare keyword search and embedding-based retrieval.
- [ ] Generate answers with citations and flag questions with insufficient evidence.
- [ ] Evaluate retrieval on questions with known supporting passages.
- [ ] Build a web interface for inspecting answers and their sources.
