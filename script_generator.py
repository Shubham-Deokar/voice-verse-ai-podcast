import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="nebius",
    api_key=os.environ.get("HF_TOKEN")
)

def generate_script(context, format_type="podcast"):
    prompts = {
        "podcast": f"""You are a podcast scriptwriter. Based ONLY on the following content, 
        write an engaging 2-host podcast script with:
        - Intro (host greetings + topic teaser)
        - Body (3-4 key discussion points from the content)
        - Conclusion (summary + takeaway)
        Keep it conversational. Label speakers as HOST1 and HOST2.
        Content: {context}""",
        
        "debate": f"""Write a structured debate script between two speakers (PRO and CON) 
        based only on the content below. Include opening statements, rebuttals, and closing.
        Content: {context}""",
        
        "narration": f"""Write a clear engaging narrative explanation of the following content 
        as if for an audiobook. Include intro, key points, and conclusion.
        Content: {context}"""
    }

    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct",
        messages=[{"role": "user", "content": prompts[format_type]}],
        max_tokens=1024
    )
    return response.choices[0].message.content