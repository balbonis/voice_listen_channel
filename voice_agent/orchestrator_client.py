import httpx

def call_orchestrator(cfg,user_text:str)->dict:
    sid=f"{cfg.user_id}:{cfg.channel}"
    p={"channel":cfg.channel,"user_id":cfg.user_id,"session_id":sid,"text":user_text}
    r=httpx.post(cfg.orchestrator_url,json=p,timeout=30);r.raise_for_status();return r.json()
