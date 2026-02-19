from gtts import gTTS

def text_to_speech(script, voice="en"):
    output_path = "/tmp/output.mp3"
    tts = gTTS(text=script, lang=voice, slow=False)
    tts.save(output_path)
    return output_path