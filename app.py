import asyncio
from flask import Flask, request, Response, jsonify
from flask_cors import CORS
import edge_tts

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})  # CORS fix: har site se allowed

DEFAULT_VOICE = "hi-IN-MadhurNeural"

@app.get("/")
def home():
    return "ludo-tts server chal raha hai"

async def synth(text, voice):
    buf = bytearray()
    async for ch in edge_tts.Communicate(text, voice).stream():
        if ch["type"] == "audio":
            buf += ch["data"]
    return bytes(buf)

@app.route("/tts", methods=["GET", "POST"])
def tts():
    body = request.get_json(silent=True) or {}
    text = (request.args.get("text") or body.get("text") or "").strip()
    voice = request.args.get("voice") or body.get("voice") or DEFAULT_VOICE
    if not text:
        return jsonify(error="text missing"), 400
    try:
        audio = asyncio.run(synth(text[:600], voice))
    except Exception as e:
        return jsonify(error=str(e)), 502
    if len(audio) < 500:
        return jsonify(error="empty audio from Edge"), 502
    return Response(audio, mimetype="audio/mpeg",
                    headers={"Cache-Control": "public, max-age=86400"})
