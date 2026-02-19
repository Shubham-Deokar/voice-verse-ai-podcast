import edge_tts
import asyncio

async def generate_audio_async(script, voice="en-US-JennyNeural", output_path="output.mp3"):
    communicate = edge_tts.Communicate(script, voice)
    await communicate.save(output_path)

def text_to_speech(script, voice="en-US-JennyNeural"):
    output_path = "/tmp/output.mp3"
    asyncio.run(generate_audio_async(script, voice, output_path))
    return output_path