"""
A minimal Gradio interface -- the fastest way to put a working AI demo
in front of a non-technical stakeholder. Calls rag_engine directly
(rather than going through the FastAPI layer) to keep the demo
self-contained; a production UI would instead call main.py's /ask
endpoint over HTTP, the same way any other client would.

Run: python ui.py
"""
import gradio as gr

from rag_engine import RAGEngine

engine = RAGEngine()


def respond(question):
    if not question.strip():
        return "Please enter a question.", ""
    result = engine.answer(question)
    sources = "\n".join(f"- {s}" for s in result["sources"])
    return result["answer"], sources


demo = gr.Interface(
    fn=respond,
    inputs=gr.Textbox(label="Ask about the company policy", placeholder="e.g. How many sick days do I get?"),
    outputs=[gr.Textbox(label="Answer"), gr.Textbox(label="Sources used")],
    title="Applied AI School -- Topic 7 Demo",
    description="A tiny RAG system over a company policy document. Built in Topics 4, 6, and 7.",
)

if __name__ == "__main__":
    demo.launch()
