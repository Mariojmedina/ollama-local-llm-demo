# Local LLM Deployment with Ollama

Ollama is a tool that makes running open‑source large language models (LLMs) on your own
machine as simple as possible. Instead of relying on a cloud API, Ollama
downloads models and hosts them locally, acting as both the model manager and
the runtime.  It hides most of the complexity of installing models and
dependencies and exposes a simple interface for interacting with them.  A few
high‑level capabilities of the tool include model management (browsing and
downloading supported models), one‑command deployment and hosting on your
infrastructure, and integration with programming languages such as Python and
JavaScript【723429258605769†L146-L170】.

Running LLMs locally has several advantages: you retain full control of your
data, avoid recurring API costs, and can customise the model for your own
applications【723429258605769†L330-L341】.  However, self‑hosting models also
requires sufficient hardware and a bit of technical setup【723429258605769†L347-L353】.
This repository provides a step‑by‑step guide for installing Ollama, running
popular models on your machine and interacting with them from Python.  It
contains a reproducible notebook, a Python script and all the configuration
needed to get started.

## Project structure

```
ollama-local-llm-demo/
├── README.md               # This document
├── requirements.txt        # Python dependencies
├── LICENSE                 # MIT licence for open use
├── notebooks/
│   └── demo_ollama.ipynb   # Jupyter notebook showcasing Ollama usage
└── scripts/
    └── demo_ollama.py      # CLI script to chat with a local model
```

## Prerequisites

Running LLMs locally can be resource‑intensive.  A system with at least
16 GB of RAM, a multi‑core CPU and ideally a GPU is recommended【723429258605769†L34-L36】.
An internet connection is required to download the Ollama application and the
model files.  Make sure you have Python installed—use a stable version rather
than the very latest release for maximum compatibility【723429258605769†L210-L217】.

## Installation

1. **Install the Ollama application.**  Visit the official [Ollama](https://ollama.com)
   website and download the application for your operating system.  Follow
   the installation instructions.  When Ollama is running you can visit
   `http://localhost:11434` in your browser to confirm it is active【723429258605769†L181-L188】.

2. **Install the Python client.**  Open a terminal and install the `ollama` package via
   pip:

   ```bash
   pip install ollama
   ```

   This command installs the Python bindings so you can integrate Ollama into
   scripts and notebooks【723429258605769†L222-L231】.

3. **Download a model.**  To download and run a model, use the Ollama CLI.  For
   example, to download Meta’s Llama 2 and start a chat session run:

   ```bash
   ollama run llama2
   ```

   This command downloads the model files and starts an interactive prompt
   where you can send messages【723429258605769†L186-L198】.  You can see the list
   of supported models on the Ollama website.

## Running the examples

### Jupyter notebook

The notebook in `notebooks/demo_ollama.ipynb` demonstrates how to use the
`ollama` Python package to communicate with a local model.  It connects to
the running Ollama service, sends a prompt and streams the response back.  To
run the notebook:

```bash
cd notebooks
jupyter notebook demo_ollama.ipynb
```

Make sure the Ollama application is running and that you have downloaded a
model (e.g. `llama2`).  Within the notebook you can experiment with
different prompts, change the model name and build custom helper functions.

### Command‑line script

If you prefer a plain command line interface, the `scripts/demo_ollama.py`
file provides a simple chat loop.  It uses the `chat` function from the
`ollama` package to stream responses as they are generated:

```python
from ollama import chat

def stream_response(user_input, model="llama2"):
    """Print a streaming response from the local model."""
    stream = chat(model=model, messages=[{'role': 'user', 'content': user_input}], stream=True)
    for chunk in stream:
        content = chunk['message']['content']
        print(content, end='', flush=True)
    print()

def main():
    print("Welcome to your local AI chatbot! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        stream_response(user_input)

if __name__ == "__main__":
    main()
```

Run the script from the project root:

```bash
python scripts/demo_ollama.py
```

This example is adapted from the FreeCodeCamp tutorial and shows how to
implement a streaming chat application【723429258605769†L242-L267】.  You can
modify the `model` parameter to use other supported models (e.g. Mistral or
Falcon) or integrate this code into your own projects.

## Fine‑tuning and customisation

While this repository focuses on running pre‑trained models, Ollama can also
serve as a foundation for fine‑tuning.  Fine‑tuning involves taking a
pre‑trained model and training it further on a domain‑specific dataset to
improve performance【723429258605769†L299-L304】.  Tools such as [Unsloth](https://unsloth.ai)
or Hugging Face’s `transformers` library make it easier to perform
fine‑tuning; refer to their documentation for more details.【723429258605769†L325-L326】

## Limitations

Self‑hosting models comes with trade‑offs.  You need a capable computer to
handle the memory and compute requirements, and running models may require
troubleshooting and technical skills【723429258605769†L347-L353】.  For
production workloads or scenarios requiring high availability, a cloud‑hosted
service may still be more appropriate.

## License

This project is licensed under the [MIT License](LICENSE).
