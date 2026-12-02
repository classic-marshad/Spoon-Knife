# Python Text Chunking Practice

## Overview

This directory contains a small Python text-chunking utility
and its unit tests.

The utility splits a string into fixed-size character chunks.
It was developed as part of hands-on GitHub practice involving
branches, pull requests, code reviews, and issue tracking.

This is a learning exercise, not a production-ready
document-processing or RAG system.

## Features

- Split text into fixed-size character chunks.
- Preserve a shorter final chunk when necessary.
- Return an empty list for empty text.
- Reject zero and negative chunk sizes.
- Include automated unit tests for normal and invalid inputs.

## Technology

- Python
- Python standard-library `unittest`

No third-party Python packages are required for this utility.

## Project Structure

```text
python_practice/
    README.md
    chunking.py
    test_chunking.py
```

- `chunking.py`: Text-chunking implementation.
- `test_chunking.py`: Unit tests.
- `README.md`: Documentation for this component.

## Prerequisites

Python 3 with support for the type annotations used in the code.

The utility has been tested locally with Python 3.14.

## Usage

Run the example script from the repository root:

```powershell
py python_practice/chunking.py
```

Alternatively, import and use the function:

```python
from python_practice.chunking import split_text

chunks = split_text("HelloWorld", 5)
print(chunks)
```

Expected output:

```text
['Hello', 'World']
```

## Input Validation

The `chunk_size` argument must be a positive integer.

Example of an invalid call:

```python
split_text("Hello", 0)
```

This raises a `ValueError`.

## Testing

Run all unit tests from the repository root:

```powershell
py -m unittest discover -s python_practice -p "test_*.py" -v
```

The tests cover:

1. Normal chunking.
2. Partial final chunks.
3. Empty input.
4. Zero chunk size.
5. Negative chunk size.
6. Text shorter than the chunk size.

## Limitations

- Chunking is based on character counts, not model tokens.
- The utility does not preserve semantic boundaries.
- It does not implement document parsing or retrieval.
- It does not integrate with an LLM or vector database.

## Learning Objectives

This component demonstrates:

- Basic Python utility development.
- Input validation.
- Unit testing.
- Git feature branches.
- Pull requests and code reviews.
- Documentation and GitHub issue tracking.
