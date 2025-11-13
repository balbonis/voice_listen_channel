import httpx

def elevenlabs_tts(cfg,reply_text:str):
    if not cfg.elevenlabs_api_key: return None
    url=f"https://api.elevenlabs.io/v1/text-to-speech/{cfg.elevenlabs_voice_id}"
    h={"xi-api-key":cfg.elevenlabs_api_key,"Accept":"audio/mpeg","Content-Type":"application/json"}
    p={"text":reply_text,"model_id":cfg.elevenlabs_model_id,"voice_settings":{"stability":0.5,"similarity_boost":0.75}}
    r=httpx.post(url,headers=h,json=p,timeout=60)
    try: r.raise_for_status()
    except: return None
    return r.content
