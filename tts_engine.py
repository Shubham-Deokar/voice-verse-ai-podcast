import edge_tts
import asyncio
import nest_asyncio

nest_asyncio.apply()

async def generate_audio_async(script, voice, output_path):
    communicate = edge_tts.Communicate(script, voice)
    await communicate.save(output_path)

def text_to_speech(script, voice="en-US-JennyNeural"):
    output_path = "/tmp/output.mp3"
    loop = asyncio.get_event_loop()
    loop.run_until_complete(generate_audio_async(script, voice, output_path))
    return output_path