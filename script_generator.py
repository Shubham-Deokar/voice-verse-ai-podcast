import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="novita",
    api_key=os.environ.get("HF_TOKEN")
)

def generate_script(context, format_type="podcast"):
    prompts = {
        "podcast": f"""You are a podcast scriptwriter. Write an engaging 2-host podcast script 
        based ONLY on the following content.
        
        Rules:
        - Label speakers as ALEX: and JAMIE: only
        - No stage directions, no [Intro Music], no [Pause], no asterisks, no brackets at all
        - Only include actual spoken dialogue
        - Structure: intro, 3-4 discussion points, conclusion
        - Keep it conversational and engaging
        
        Content: {context}""",
        
        "debate": f"""Write a structured debate script between two speakers based ONLY on this content.
        
        Rules:
        - Label speakers as PRO: and CON: only  
        - No stage directions, no brackets, no asterisks
        - Only actual spoken dialogue
        - Include opening statements, rebuttals, closing arguments
        
        Content: {context}""",
        
        "narration": f"""Write a clear engaging audiobook-style narration based ONLY on this content.
        
        Rules:
        - No stage directions, no brackets, no asterisks
        - Only the actual narration text
        - Include intro, key points, conclusion
        
        Content: {context}"""
    }

    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct",
        messages=[{"role": "user", "content": prompts[format_type]}],
        max_tokens=1024
    )
    return response.choices[0].message.content