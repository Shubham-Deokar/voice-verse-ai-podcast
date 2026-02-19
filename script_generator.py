import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="novita",
    api_key=os.environ.get("HF_TOKEN")
)

def generate_script(context, format_type="podcast"):

    # Safety cap — trim context if still too long
    # Llama 3.3 70B has ~128k context but API providers
    # often have lower limits on free tier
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

    prompts = {
        "podcast": f"""You are a podcast scriptwriter. Write an engaging 2-host podcast script 
        based ONLY on the following content.
        
        Rules:
        - Label speakers as ALEX: and JAMIE: only
        - No stage directions, no [Intro Music], no [Pause], no asterisks, no brackets at all
        - Only include actual spoken dialogue
        - Structure: intro, multiple discussion points covering ALL themes, conclusion
        - Keep it conversational and engaging
        - {length_instruction}
        
        Content: {context}""",

        "debate": f"""Write a structured debate script between two speakers based ONLY on this content.
        
        Rules:
        - Label speakers as PRO: and CON: only
        - No stage directions, no brackets, no asterisks
        - Only actual spoken dialogue
        - Include opening statements, multiple rebuttals covering ALL themes, closing arguments
        - {length_instruction}
        
        Content: {context}""",

        "narration": f"""Write a clear engaging audiobook-style narration based ONLY on this content.
        
        Rules:
        - No stage directions, no brackets, no asterisks
        - Only the actual narration text
        - Cover ALL major themes with intro, detailed body, conclusion
        - {length_instruction}
        
        Content: {context}"""
    }

    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct",
        messages=[{"role": "user", "content": prompts[format_type]}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content