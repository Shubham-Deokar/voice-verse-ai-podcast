import gradio as gr
import os
from rag_pipeline import extract_text, extract_from_url, build_index, retrieve
from script_generator import generate_script
from tts_engine import text_to_speech

def estimate_duration(file, url):
    try:
        if file is not None:
            text = extract_text(file.name)
        elif url and url.strip():
            text = extract_from_url(url.strip())
        else:
            return ""
        words = len(text.split())
        minutes = round(words / 130)
        return f"📊 ~{words} words → estimated audio: {minutes}–{minutes+2} mins"
    except:
        return ""

def process_document(file, url_input, topic_query, format_type, style):
    try:
        # Determine source — file takes priority over URL
        if file is not None:
            text = extract_text(file.name)
            source_label = "document"
        elif url_input and url_input.strip():
            text = extract_from_url(url_input.strip())
            source_label = "URL"
        else:
            return "⚠️ Please upload a document or enter a URL.", None

        if not text.strip():
            return "⚠️ Could not extract text. Try a different file or URL.", None

        index, chunks = build_index(text)
        query = topic_query if topic_query.strip() else "main topics and key points"
        context = retrieve(query, index, chunks)

        # Pass style to generate_script
        script = generate_script(context, format_type, style)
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
    font-family: 'DM Mono', monospace;
}

.hero-pills {
    display: flex;
    gap: 8px;
    margin-top: 24px;
    flex-wrap: wrap;
}

.pill { padding: 6px 14px; border-radius: 4px; font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; font-family: 'DM Mono', monospace; font-weight: 500; }
.pill-orange { background: rgba(255,107,53,0.12); color: var(--accent); border: 1px solid rgba(255,107,53,0.25); }
.pill-purple { background: rgba(124,58,237,0.12); color: #a78bfa; border: 1px solid rgba(124,58,237,0.25); }
.pill-cyan { background: rgba(6,182,212,0.12); color: var(--accent3); border: 1px solid rgba(6,182,212,0.25); }
.pill-green { background: rgba(16,185,129,0.12); color: #34d399; border: 1px solid rgba(16,185,129,0.25); }

.section-label {
    font-size: 10px !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: var(--text-muted) !important;
    margin-bottom: 8px !important;
    font-family: 'DM Mono', monospace !important;
}

.divider { height: 1px; background: var(--border); margin: 20px 0; }

.upload-area {
    border: 1.5px dashed var(--border) !important;
    border-radius: 8px !important;
    background: var(--surface2) !important;
    margin-bottom: 12px !important;
}

.gr-textbox textarea, .gr-textbox input {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
}

.format-info {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-top: 12px;
}

.format-card {
    padding: 10px;
    border-radius: 6px;
    border: 1px solid var(--border);
    background: var(--surface2);
    text-align: center;
    font-size: 11px;
    font-family: 'DM Mono', monospace;
    color: var(--text-muted);
}

.format-card-icon { font-size: 18px; margin-bottom: 4px; display: block; }
.format-card-name { color: var(--text); font-weight: 500; margin-bottom: 2px; }

.pipeline {
    display: flex;
    align-items: center;
    gap: 0;
    margin: 20px 0 0;
    padding: 14px;
    background: var(--surface2);
    border-radius: 8px;
    border: 1px solid var(--border);
}

.pipe-step { flex: 1; text-align: center; font-size: 10px; color: var(--text-muted); letter-spacing: 0.08em; text-transform: uppercase; font-family: 'DM Mono', monospace; }
.pipe-step-icon { font-size: 16px; margin-bottom: 3px; display: block; }
.pipe-arrow { color: var(--border); font-size: 14px; padding: 0 2px; flex-shrink: 0; }

.footer {
    padding: 16px 48px;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: var(--text-muted);
    font-family: 'DM Mono', monospace;
    background: var(--surface);
}

.footer-tag { color: var(--accent); }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

label span, .gr-form label {
    font-family: 'DM Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: var(--text-muted) !important;
}
"""

with gr.Blocks(css=custom_css, title="VoiceVerse") as demo:

    gr.HTML("""
    <div class="hero-header">
        <div class="hero-badge">🎙 AI Audio Studio</div>
        <h1 class="hero-title">Voice<span>Verse</span></h1>
        <p class="hero-sub">Transform any document or URL into professional audio content</p>
        <div class="hero-pills">
            <span class="pill pill-orange">RAG Grounded</span>
            <span class="pill pill-purple">Llama 3.3 70B</span>
            <span class="pill pill-cyan">Dual Voice</span>
            <span class="pill pill-green">URL Support</span>
        </div>
    </div>
    """)

    with gr.Row():

        # Left Panel
        with gr.Column(scale=4):

            gr.HTML('<p class="section-label">01 — Input Source</p>')
            file_input = gr.File(
                label="Upload Document (PDF, TXT, DOCX)",
                file_types=[".pdf", ".txt", ".docx"],
                elem_classes=["upload-area"]
            )

            # NEW — URL input
            gr.HTML('<p class="section-label" style="margin-top:8px">— or paste a URL —</p>')
            url_input = gr.Textbox(
                label="",
                placeholder="https://example.com/article or blog post URL...",
                lines=1
            )

            # NEW — duration estimate
            duration_label = gr.Textbox(
                label="",
                interactive=False,
                visible=True,
                lines=1,
                placeholder=""
            )

            gr.HTML('<div class="divider"></div>')
            topic_input = gr.Textbox(
                label="What should the audio focus on?",
                placeholder="Leave blank for full overview, or type e.g. 'financial risks', 'CSV strategy', 'key findings'",
                lines=2
            )

            gr.HTML('<div class="divider"></div>')
            gr.HTML('<p class="section-label">02 — Output Format</p>')
            format_select = gr.Dropdown(
                choices=["podcast", "debate", "narration"],
                value="podcast",
                label=""
            )

            gr.HTML("""
            <div class="format-info">
                <div class="format-card"><span class="format-card-icon">🎙️</span><div class="format-card-name">Podcast</div>Alex + Jamie dual voice</div>
                <div class="format-card"><span class="format-card-icon">⚖️</span><div class="format-card-name">Debate</div>PRO vs CON voices</div>
                <div class="format-card"><span class="format-card-icon">📖</span><div class="format-card-name">Narration</div>Single storyteller</div>
            </div>
            """)

            gr.HTML('<div class="divider"></div>')

            # NEW — Style selector
            gr.HTML('<p class="section-label">03 — Tone & Style</p>')
            style_select = gr.Dropdown(
                choices=["Casual & Conversational", "News Style", "Academic Lecture", "Storytelling"],
                value="Casual & Conversational",
                label=""
            )

            gr.HTML('<div class="divider"></div>')

            generate_btn = gr.Button("⚡ Generate Audio", variant="primary")

            gr.HTML("""
            <div class="pipeline">
                <div class="pipe-step"><span class="pipe-step-icon">📄</span>Extract</div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step"><span class="pipe-step-icon">🔍</span>RAG</div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step"><span class="pipe-step-icon">🧠</span>LLM</div>
                <span class="pipe-arrow">→</span>
                <div class="pipe-step"><span class="pipe-step-icon">🔊</span>TTS</div>
            </div>
            """)

        # Right Panel
        with gr.Column(scale=5):

            gr.HTML('<p class="section-label">Generated Script</p>')
            script_output = gr.Textbox(
                label="",
                lines=20,
                placeholder="Your generated script will appear here...",
            )

            # NEW — Download button
            script_download = gr.DownloadButton(
                label="⬇️ Download Script as TXT",
                visible=False
            )

            gr.HTML('<p class="section-label" style="margin-top:20px">Generated Audio</p>')
            audio_output = gr.Audio(label="", type="filepath")

            # NEW — Synthetic content disclaimer (Assignment Section 9 requirement)
            gr.HTML("""
            <p style="font-size:11px; color:#6b6b80; margin-top:10px; padding: 8px 12px;
               border: 1px solid #2a2a3a; border-radius:6px; background:#111118;">
               ⚠️ <strong style="color:#ff6b35">Synthetic Content Notice:</strong>
               This audio is AI-generated using RAG-grounded synthesis from your uploaded source material.
               Not intended to represent original human speech or opinions.
            </p>
            """)

    gr.HTML("""
    <div class="footer">
        <span>VoiceVerse · PGDM Maker Lab Assignment · SPJIMR</span>
        <span class="footer-tag">RAG + Llama 3.3 70B + gTTS · Deployed on HF Spaces</span>
    </div>
    """)

    # Update duration estimate when file or URL changes
    file_input.change(fn=estimate_duration, inputs=[file_input, url_input], outputs=[duration_label])
    url_input.change(fn=estimate_duration, inputs=[file_input, url_input], outputs=[duration_label])

    # Main generate function
    def process_and_enable_download(file, url, topic, fmt, style):
        script, audio = process_document(file, url, topic, fmt, style)

        # Save script to temp file for download
        if script and not script.startswith("❌") and not script.startswith("⚠️"):
            tmp_path = "/tmp/voiceverse_script.txt"
            with open(tmp_path, "w") as f:
                f.write(script)
            return script, audio, gr.DownloadButton(value=tmp_path, visible=True)
        return script, audio, gr.DownloadButton(visible=False)

    generate_btn.click(
        fn=process_and_enable_download,
        inputs=[file_input, url_input, topic_input, format_select, style_select],
        outputs=[script_output, audio_output, script_download]
    )

demo.launch()