"""Observer-only Hermes session lifecycle telemetry plugin."""
from __future__ import annotations
import json, os, time
from pathlib import Path

OUTPUT = Path(os.environ["HERMES_SESSION_TELEMETRY_PATH"]) if "HERMES_SESSION_TELEMETRY_PATH" in os.environ else Path.home() / ".local/state/hermes/session-telemetry.jsonl"

def profile_name() -> str:
    home=Path(os.environ.get("HERMES_HOME", str(Path.home()/".hermes"))).resolve()
    return home.name if home.name != ".hermes" else "default"

def register(ctx):
    def on_event(event_type: str, context: dict, **kwargs):
        del kwargs
        allowed={"platform","chat_type","session_id","session_key","thread_id","user_id","iteration","compression_count","in_place"}
        event={"timestamp":time.time(),"event":event_type,"profile":profile_name(),"source":"hermes:session-hook"}
        event.update({k: context.get(k) for k in allowed if k in context})
        try:
            OUTPUT.parent.mkdir(parents=True,exist_ok=True)
            with OUTPUT.open("a",encoding="utf-8") as fh: fh.write(json.dumps(event,separators=(",",":"))+"\n")
            os.chmod(OUTPUT,0o600)
        except OSError: pass
    for event in ("on_session_start","on_session_end","on_session_finalize","on_session_reset","on_skill_lifecycle"):
        ctx.register_hook(event,on_event)
