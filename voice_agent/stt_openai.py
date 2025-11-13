from openai import OpenAI

def transcribe_with_whisper(api_key,filename):
    c=OpenAI(api_key=api_key)
    with open(filename,"rb") as f: t=c.audio.transcriptions.create(model="whisper-1",file=f)
    return t.text.strip()
