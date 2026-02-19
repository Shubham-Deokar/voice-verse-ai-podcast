from gtts import gTTS
from pydub import AudioSegment
import re
import os

# Voice mapping - different accents for different speakers
VOICE_MAP = {
    "ALEX": {"lang": "en", "tld": "com"},       # American accent
    "JAMIE": {"lang": "en", "tld": "co.uk"},     # British accent
    "PRO": {"lang": "en", "tld": "com"},
    "CON": {"lang": "en", "tld": "com.au"},      # Australian accent
}

def clean_line(text):
    # Remove any remaining brackets or stage directions
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'\*.*?\*', '', text)
    text = text.strip()
    return text

def text_to_speech(script, format_type="podcast"):
    output_path = "/tmp/output.mp3"
    
    if format_type == "narration":
        # Single voice for narration
        cleaned = re.sub(r'\[.*?\]', '', script)
        cleaned = re.sub(r'\*.*?\*', '', cleaned).strip()
        tts = gTTS(text=cleaned, lang="en", tld="com", slow=False)
        tts.save(output_path)
        return output_path
    
    # For podcast and debate — split by speaker
    lines = script.split('\n')
    combined = AudioSegment.empty()
    silence = AudioSegment.silent(duration=500)  # 0.5s pause between speakers
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Detect speaker
        speaker = None
        text = line
        for spk in VOICE_MAP.keys():
            if line.upper().startswith(spk + ":"):
                speaker = spk
                text = line[len(spk)+1:].strip()
                break
        
        if not speaker or not text:
            continue
        
        text = clean_line(text)
        if not text:
            continue
        
        try:
            voice = VOICE_MAP[speaker]
            temp_path = f"/tmp/{speaker}_temp.mp3"
            tts = gTTS(text=text, lang=voice["lang"], tld=voice["tld"], slow=False)
            tts.save(temp_path)
            
            segment = AudioSegment.from_mp3(temp_path)
            combined += segment + silence
            os.remove(temp_path)
        except Exception as e:
            print(f"Skipping line due to error: {e}")
            continue
    
    if len(combined) == 0:
        # Fallback: just read the whole script
        tts = gTTS(text=script, lang="en", slow=False)
        tts.save(output_path)
    else:
        combined.export(output_path, format="mp3")
    
    return output_path