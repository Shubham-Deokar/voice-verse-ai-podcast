import gradio as gr
import os
from rag_pipeline import extract_text, build_index, retrieve
from script_generator import generate_script
from tts_engine import text_to_speech

def process_document(file, topic_query, format_type, voice):
    try:
        if file is None:
            return "Please upload a document first.", None
        
        # Step 1: Extract text
        text = extract_text(file.name)
        if not text.strip():
            return "Error: Could not extract text from document.", None
        
        # Step 2: RAG - build index and retrieve
        index, chunks = build_index(text)
        query = topic_query if topic_query.strip() else "main topics and key points"
        context = retrieve(query, index, chunks)
        
        # Step 3: Generate script
        script = generate_script(context, format_type)
        
        # Step 4: Convert to speech — pass format_type here
        audio_path = text_to_speech(script, format_type)
        
        return script, audio_path
    
    except Exception as e:
        return f"Error: {str(e)}", None

with gr.Blocks(title="VoiceVerse – Document to Audio") as demo:
    gr.Markdown("# 🎙️ VoiceVerse\n### Transform documents into engaging audio content")
    
    with gr.Row():
        with gr.Column():
            file_input = gr.File(
                label="Upload Document (PDF, TXT, DOCX)",
                file_types=[".pdf", ".txt", ".docx"]
            )
            topic_input = gr.Textbox(
                label="Focus Topic (optional)",
                placeholder="e.g. main findings, RAG pipeline, key arguments..."
            )
            format_select = gr.Dropdown(
                choices=["podcast", "debate", "narration"],
                label="Output Format",
                value="podcast"
            )
            generate_btn = gr.Button("🎧 Generate Audio", variant="primary")
        
        with gr.Column():
            script_output = gr.Textbox(label="Generated Script", lines=20)
            audio_output = gr.Audio(label="Generated Audio", type="filepath")
    
    generate_btn.click(
        fn=process_document,
        inputs=[file_input, topic_input, format_select],
        outputs=[script_output, audio_output]
    )

demo.launch()