import os
from google import genai

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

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
        
        "narration": f"""Write a clear, engaging narrative explanation of the following content 
        as if for an audiobook. Include intro, key points, and conclusion.
        Content: {context}"""
    }
    
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompts[format_type]
    )
    return response.text