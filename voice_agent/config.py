from dataclasses import dataclass
import os
from dotenv import load_dotenv
load_dotenv()
@dataclass
class VoiceAgentConfig:
    openai_api_key:str
    orchestrator_url:str
    elevenlabs_api_key:str|None
    elevenlabs_voice_id:str
    elevenlabs_model_id:str
    user_id:str="voice-user-1"
    channel:str="voice"
    samplerate:int=16000
    duration_seconds:int=5

def load_config()->VoiceAgentConfig:
    k=os.getenv("OPENAI_API_KEY");u=os.getenv("ORCHESTRATOR_URL")
    ek=os.getenv("ELEVENLABS_API_KEY");vid=os.getenv("ELEVENLABS_VOICE_ID","EXAVITQu4vr4xnSDxMaL")
    mid=os.getenv("ELEVENLABS_MODEL_ID","eleven_multilingual_v2")
    if not k: raise RuntimeError("OPENAI_API_KEY not set")
    if not u: raise RuntimeError("ORCHESTRATOR_URL not set")
    return VoiceAgentConfig(k,u,ek,vid,mid)
