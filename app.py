import gradio as gr
import os
from rag_pipeline import extract_text, build_index, retrieve
from script_generator import generate_script
from tts_engine import text_to_speech

def process_document(file, topic_query, format_type):
    try:
        if file is None:
            return "⚠️ Please upload a document first.", None

        text = extract_text(file.name)
        if not text.strip():
            return "⚠️ Could not extract text from document. Try a different file.", None

        index, chunks = build_index(text)
        query = topic_query if topic_query.strip() else "main topics and key points"
        context = retrieve(query, index, chunks)

        script = generate_script(context, format_type)
        audio_path = text_to_speech(script, format_type)

        return script, audio_path

    except Exception as e:
        return f"❌ Error: {str(e)}", None


custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&display=swap');

:root {
    --bg: #0a0a0f;
    --surface: #111118;
    --surface2: #1a1a24;
    --border: #2a2a3a;
    --accent: #ff6b35;
    --accent2: #7c3aed;
    --accent3: #06b6d4;
    --text: #e8e8f0;
    --text-muted: #6b6b80;
    --success: #10b981;
}

* { box-sizing: border-box; }

body, .gradio-container {
    background: var(--bg) !important;
    font-family: 'DM Mono', monospace !important;
    color: var(--text) !important;
}

.gradio-container {
    max-width: 1400px !important;
    margin: 0 auto !important;
    padding: 0 !important;
}

/* Hero Header */
.hero-header {
    position: relative;
    padding: 48px 48px 32px;
    border-bottom: 1px solid var(--border);
    overflow: hidden;
    background: linear-gradient(135deg, #0a0a0f 0%, #12101f 50%, #0a0f1a 100%);
}

.hero-header::before {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(124,58,237,0.15) 0%, transparent 70%);
    pointer-events: none;
}

.hero-header::after {
    content: '';
    position: absolute;
    bottom: -60px; left: 30%;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(255,107,53,0.1) 0%, transparent 70%);
    pointer-events: none;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255,107,53,0.1);
    border: 1px solid rgba(255,107,53,0.3);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 11px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 16px;
    font-family: 'DM Mono', monospace;
}

.hero-title {
    font-family: 'Syne', sans-serif !important;
    font-size: clamp(42px, 6vw, 72px) !important;
    font-weight: 800 !important;
    line-height: 1 !important;
    letter-spacing: -0.03em !important;
    margin: 0 0 12px !important;
    background: linear-gradient(135deg, #ffffff 0%, #a0a0c0 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-title span {
    background: linear-gradient(135deg, var(--accent) 0%, #ff9f1c 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-sub {
    font-size: 14px !important;
    color: var(--text-muted) !important;
    letter-spacing: 0.02em;
    font-family: 'DM Mono', monospace;
}

.hero-pills {
    display: flex;
    gap: 8px;
    margin-top: 24px;
    flex-wrap: wrap;
}

.pill {
    padding: 6px 14px;
    border-radius: 4px;
    font-size: 11px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-family: 'DM Mono', monospace;
    font-weight: 500;
}

.pill-orange { background: rgba(255,107,53,0.12); color: var(--accent); border: 1px solid rgba(255,107,53,0.25); }
.pill-purple { background: rgba(124,58,237,0.12); color: #a78bfa; border: 1px solid rgba(124,58,237,0.25); }
.pill-cyan { background: rgba(6,182,212,0.12); color: var(--accent3); border: 1px solid rgba(6,182,212,0.25); }

/* Main layout */
.main-layout {
    display: grid;
    grid-template-columns: 420px 1fr;
    min-height: calc(100vh - 200px);
}

.left-panel {
    border-right: 1px solid var(--border);
    padding: 32px;
    background: var(--surface);
}

.right-panel {
    padding: 32px;
    background: var(--bg);
}

/* Section labels */
.section-label {
    font-size: 10px !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: var(--text-muted) !important;
    margin-bottom: 8px !important;
    font-family: 'DM Mono', monospace !important;
}

/* Upload area */
.upload-area {
    border: 1.5px dashed var(--border) !important;
    border-radius: 8px !important;
    background: var(--surface2) !important;
    transition: all 0.2s ease !important;
    margin-bottom: 20px !important;
}

.upload-area:hover {
    border-color: var(--accent) !important;
    background: rgba(255,107,53,0.05) !important;
}

/* Input fields */
.gr-textbox textarea, .gr-textbox input {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
    padding: 10px 14px !important;
    transition: border-color 0.2s !important;
}

.gr-textbox textarea:focus, .gr-textbox input:focus {
    border-color: var(--accent) !important;
    outline: none !important;
    box-shadow: 0 0 0 3px rgba(255,107,53,0.1) !important;
}

/* Dropdown */
.gr-dropdown select, select {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
    padding: 10px 14px !important;
}

/* Generate button */
.generate-btn {
    width: 100% !important;
    padding: 14px !important;
    background: var(--accent) !important;
    border: none !important;
    border-radius: 6px !important;
    color: white !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    margin-top: 8px !important;
    position: relative !important;
    overflow: hidden !important;
}

.generate-btn:hover {
    background: #ff8555 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 24px rgba(255,107,53,0.3) !important;
}

/* Pipeline steps */
.pipeline {
    display: flex;
    align-items: center;
    gap: 0;
    margin: 24px 0;
    padding: 16px;
    background: var(--surface2);
    border-radius: 8px;
    border: 1px solid var(--border);
}

.pipe-step {
    flex: 1;
    text-align: center;
    font-size: 10px;
    color: var(--text-muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-family: 'DM Mono', monospace;
}

.pipe-step-icon {
    font-size: 18px;
    margin-bottom: 4px;
    display: block;
}

.pipe-arrow {
    color: var(--border);
    font-size: 16px;
    padding: 0 4px;
    flex-shrink: 0;
}

/* Output panels */
.output-label {
    font-family: 'Syne', sans-serif !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    color: var(--text-muted) !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
    margin-bottom: 10px !important;
    display: flex !important;
    align-items: center !important;
    gap: 8px !important;
}

.script-box textarea {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 12.5px !important;
    line-height: 1.7 !important;
    padding: 16px !important;
}

/* Audio player */
.gr-audio {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 16px !important;
    margin-top: 16px !important;
}

/* Format cards */
.format-info {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-top: 20px;
}

.format-card {
    padding: 12px;
    border-radius: 6px;
    border: 1px solid var(--border);
    background: var(--surface2);
    text-align: center;
    font-size: 11px;
    font-family: 'DM Mono', monospace;
    color: var(--text-muted);
}

.format-card-icon { font-size: 20px; margin-bottom: 6px; display: block; }
.format-card-name { color: var(--text); font-weight: 500; margin-bottom: 2px; }

/* Divider */
.divider {
    height: 1px;
    background: var(--border);
    margin: 24px 0;
}

/* Footer */
.footer {
    padding: 16px 48px;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 11px;
    color: var(--text-muted);
    font-family: 'DM Mono', monospace;
    background: var(--surface);
}

.footer-tag {
    color: var(--accent);
}

/* Scrollbar */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }

/* Label overrides */
label span, .gr-form label {
    font-family: 'DM Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: var(--text-muted) !important;
}
"""

with gr.Blocks(css=custom_css, title="VoiceVerse") as demo:

    # Hero Header
    gr.HTML("""
    <div class="hero-header">
        <div class="hero-badge">🎙 AI Audio Studio</div>
        <h1 class="hero-title">Voice<span>Verse</span></h1>
        <p class="hero-sub">Transform any document into professional audio content using RAG + LLM + TTS</p>
        <div class="hero-pills">
            <span class="pill pill-orange">RAG Grounded</span>
            <span class="pill pill-purple">Llama 3.3 70B</span>
            <span class="pill pill-cyan">Dual Voice</span>
        </div>
    </div>
    """)

    with gr.Row(elem_classes=["main-layout"]):

        # Left Panel — Controls
        with gr.Column(elem_classes=["left-panel"]):

            gr.HTML('<p class="section-label">01 — Upload Document</p>')
            file_input = gr.File(
                label="",
                file_types=[".pdf", ".txt", ".docx"],
                elem_classes=["upload-area"]
            )

            gr.HTML('<div class="divider"></div>')
            gr.HTML('<p class="section-label">02 — Focus Topic</p>')
            topic_input = gr.Textbox(
                label="What should the audio focus on?",
                placeholder="Leave blank for full document overview, or type a specific topic e.g. 'financial risks', 'conclusions', 'methodology'",
                lines=2
            )

            gr.HTML('<div class="divider"></div>')
            gr.HTML('<p class="section-label">03 — Output Format</p>')
            format_select = gr.Dropdown(
                choices=["podcast", "debate", "narration"],
                value="podcast",
                label=""
            )

            gr.HTML("""
            <div class="format-info">
                <div class="format-card">
                    <span class="format-card-icon">🎙️</span>
                    <div class="format-card-name">Podcast</div>
                    Alex + Jamie dual voice
                </div>
                <div class="format-card">
                    <span class="format-card-icon">⚖️</span>
                    <div class="format-card-name">Debate</div>
                    PRO vs CON voices
                </div>
                <div class="format-card">
                    <span class="format-card-icon">📖</span>
                    <div class="format-card-name">Narration</div>
                    Single storyteller
                </div>
            </div>
            """)

            gr.HTML('<div class="divider"></div>')

            generate_btn = gr.Button(
                "⚡ Generate Audio",
                variant="primary",
                elem_classes=["generate-btn"]
            )

            # Pipeline visualization
            gr.HTML("""
            <div class="pipeline">
                <div class="pipe-step">
                    <span class="pipe-step-icon">📄</span>
                    Extract
                </div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step">
                    <span class="pipe-step-icon">🔍</span>
                    RAG
                </div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step">
                    <span class="pipe-step-icon">🧠</span>
                    LLM
                </div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step">
                    <span class="pipe-step-icon">🔊</span>
                    TTS
                </div>
            </div>
            """)

        # Right Panel — Output
        with gr.Column(elem_classes=["right-panel"]):

            gr.HTML('<p class="section-label">Generated Script</p>')
            script_output = gr.Textbox(
                label="",
                lines=22,
                placeholder="Your generated script will appear here...\n\nThe script is grounded in your uploaded document via RAG retrieval, then rewritten for spoken audio format by Llama 3.3 70B.",
                elem_classes=["script-box"]
            )

            gr.HTML('<p class="section-label" style="margin-top:20px">Generated Audio</p>')
            audio_output = gr.Audio(
                label="",
                type="filepath"
            )

    # Footer
    gr.HTML("""
    <div class="footer">
        <span>VoiceVerse · PGDM Maker Lab Assignment · SPJIMR</span>
        <span class="footer-tag">RAG + Llama 3.3 70B + gTTS · Deployed on HF Spaces</span>
    </div>
    """)

    generate_btn.click(
        fn=process_document,
        inputs=[file_input, topic_input, format_select],
        outputs=[script_output, audio_output]
    )

demo.launch()
