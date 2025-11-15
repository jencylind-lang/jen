import gradio as gr
import ollama
import json
import re
from typing import List

def generate_blog(topic: str, tone: str, length: str, outline: str) -> str:
    """
    Generate a blog post using Ollama and a local LLM model.
    """
   
    topic = re.sub(r'[^\w\s]', '', topic).strip()
    tone = tone.strip()
    length = length.strip()
    outline = outline.strip()

 
    prompt = f"""
Write a blog post about "{topic}" in a {tone} tone,
approximately {length} words.
Use the following outline:
{outline}
Make it well-structured, engaging, and plagiarism-free.
"""

    try:
       
        response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
        blog_content = response['message']['content']
        return blog_content
    except Exception as e:
        return f"Error generating blog: {str(e)}. Make sure Ollama is running and the model is pulled."

def create_interface():
    with gr.Blocks() as demo:
        gr.Markdown("# AI-Powered Blog Content Generator")
        gr.Markdown("Generate structured blog posts using local LLMs via Ollama.")

        with gr.Row():
            topic_input = gr.Textbox(label="Blog Topic", placeholder="e.g., Role of AI in Education")
            tone_input = gr.Dropdown(label="Writing Tone", choices=["Informative", "Conversational", "Formal", "Casual"], value="Informative")

        with gr.Row():
            length_input = gr.Textbox(label="Desired Length", placeholder="e.g., 300 words")
            outline_input = gr.Textbox(label="Blog Outline", placeholder="e.g., Introduction\nKey Applications\nFuture Trends\nConclusion", lines=5)

        generate_btn = gr.Button("Generate Blog Post")
        output = gr.Textbox(label="Generated Blog Content", lines=20, interactive=False)

        generate_btn.click(fn=generate_blog, inputs=[topic_input, tone_input, length_input, outline_input], outputs=output)

    return demo

if __name__ == "__main__":
    demo = create_interface()
    demo.launch()
