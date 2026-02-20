import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="novita",
    api_key=os.environ.get("HF_TOKEN")
)

# NEW — style instructions mapping
STYLE_INSTRUCTIONS = {
    "Casual & Conversational": "Use a relaxed, friendly tone. Speak like two friends discussing the topic over coffee.",
    "News Style": "Use a formal, authoritative tone. Speak like professional news anchors presenting a story.",
    "Academic Lecture": "Use a structured, educational tone. Explain concepts clearly as if teaching students.",
    "Storytelling": "Use a narrative, engaging tone. Build the content like a story with tension and resolution."
}

def generate_script(context, format_type="podcast", style="Casual & Conversational"):

    if len(context) > 5000:
        context = context[:5000] + "..."

    word_count = len(context.split())
    if word_count > 3000:
        length_instruction = "This is a large document. Cover all major themes comprehensively. Write a longer, detailed script."
        max_tokens = 2048
    elif word_count > 1500:
        length_instruction = "Cover all key points thoroughly."
        max_tokens = 1500
    else:
        length_instruction = "Cover the main points clearly."
        max_tokens = 1024

    # NEW — get style instruction
    style_instruction = STYLE_INSTRUCTIONS.get(style, STYLE_INSTRUCTIONS["Casual & Conversational"])

    prompts = {
        "podcast": f"""You are a podcast scriptwriter. Write an engaging 2-host podcast script 
        based ONLY on the following content.
        
        Rules:
        - Label speakers as ALEX: and JAMIE: only
        - No stage directions, no [Intro Music], no [Pause], no asterisks, no brackets at all
        - Only include actual spoken dialogue
        - Structure: intro, multiple discussion points covering ALL themes, conclusion
        - {style_instruction}
        - {length_instruction}
        
        Content: {context}""",

        "debate": f"""Write a structured debate script between two speakers based ONLY on this content.
        
        Rules:
        - Label speakers as PRO: and CON: only
        - No stage directions, no brackets, no asterisks
        - Only actual spoken dialogue
        - Include opening statements, rebuttals, closing arguments
        - {style_instruction}
        - {length_instruction}
        
        Content: {context}""",

        "narration": f"""Write a clear engaging narration based ONLY on this content.
        
        Rules:
        - No stage directions, no brackets, no asterisks
        - Only the actual narration text
        - Cover ALL major themes with intro, detailed body, conclusion
        - {style_instruction}
        - {length_instruction}
        
        Content: {context}"""
    }

    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct",
        messages=[{"role": "user", "content": prompts[format_type]}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content