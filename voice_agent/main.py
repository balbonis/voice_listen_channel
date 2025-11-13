from .config import load_config
from .audio_io import record_audio, play_audio_file
from .stt_openai import transcribe_with_whisper
from .orchestrator_client import call_orchestrator
from .tts_elevenlabs import elevenlabs_tts

def save_mp3_and_play(b,filename="reply.mp3"):
    with open(filename,"wb") as f: f.write(b)
    play_audio_file(filename)

def main():
    cfg=load_config()
    while True:
        cmd=input("Press Enter to speak, q to quit: ")
        if cmd=="q": break
        wav=record_audio("recording.wav",cfg.samplerate,cfg.duration_seconds)
        text=transcribe_with_whisper(cfg.openai_api_key,wav)
        resp=call_orchestrator(cfg,text)
        reply=resp.get("reply_text") or resp.get("reply",{}).get("reply_text")
        audio=elevenlabs_tts(cfg,reply)
        if audio: save_mp3_and_play(audio)

if __name__=="__main__": main()
