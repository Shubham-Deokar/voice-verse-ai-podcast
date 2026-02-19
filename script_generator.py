import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel("gemini-1.5-flash")

def generate_script(context, format_type="podcast"):
    prompts = {
        "podcast": f"""You are a podcast scriptwriter. Based ONLY on the following content, 
        write an engaging 2-host podcast script with:
        - Intro (host greetings + topic teaser)
        - Body (3–4 key discussion points from the content)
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
    response = model.generate_content(prompts[format_type])
    return response.text