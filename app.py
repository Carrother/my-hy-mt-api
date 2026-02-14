# app.py
from flask import Flask, request, jsonify
import subprocess
import json

app = Flask(__name__)

@app.route("/v1/chat/completions", methods=["POST"])
def translate():
    data = request.json
    user_input = data.get("messages", [{}])[0].get("content", "")

    # 调用 run_openapi.py 进行推理
    result = subprocess.run([
        "python", "inference/run_openapi.py",
        "--model_name_or_path", "Tencent/HY-MT1.5-1.8B",
        "--input_text", user_input,
        "--output_lang", "zh"
    ], capture_output=True, text=True)

    if result.returncode == 0:
        output = result.stdout.strip()
        return jsonify({
            "choices": [
                {
                    "message": {
                        "role": "assistant",
                        "content": output
                    }
                }
            ]
        })
    else:
        return jsonify({"error": result.stderr}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)