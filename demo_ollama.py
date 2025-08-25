"""
Command‑line chat script for interacting with a local model via Ollama.

This script demonstrates how to stream responses from a locally hosted
language model using the `ollama` Python package.  Make sure the Ollama
application is running and that you've downloaded a model (e.g. `llama2`) by
running `ollama run llama2` before executing this script.

Example usage:

    python scripts/demo_ollama.py

You can then type prompts at the `You:` prompt and see the model's responses
streamed back in the terminal.  Type `exit` or `quit` to end the session.
"""

from ollama import chat


def stream_response(user_input: str, model: str = "llama2") -> None:
    """Print a streaming response from the local model.

    Parameters
    ----------
    user_input: str
        The prompt or question to send to the model.
    model: str, optional
        The name of the model to query.  Defaults to ``"llama2"``.
    """
    stream = chat(model=model, messages=[{"role": "user", "content": user_input}], stream=True)
    for chunk in stream:
        content = chunk["message"]["content"]
        print(content, end="", flush=True)
    print()


def main() -> None:
    """Run an interactive chat loop until the user exits."""
    print("Welcome to your local AI chatbot! Type 'exit' or 'quit' to stop.\n")
    while True:
        try:
            user_input = input("You: ")
        except EOFError:
            # Handle Ctrl+D to exit gracefully
            print("\nGoodbye!")
            break
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        stream_response(user_input)


if __name__ == "__main__":
    main()