from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

BACKEND_URL = "http://localhost:8002"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'files' not in request.files:
        return jsonify({"error": "No files uploaded"}), 400
    
    files = []
    for file in request.files.getlist('files'):
        filename = file.filename
        content = file.read()
        files.append(("files", (filename, content, "application/octet-stream")))
    
    try:
        response = requests.post(f"{BACKEND_URL}/upload_documents", files=files, timeout=30)
        return response.content, response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/query', methods=['POST'])
def query():
    data = request.get_json()
    question = data.get('question', '')
    
    try:
        response = requests.post(f"{BACKEND_URL}/query", json={"question": question}, timeout=30)
        return response.content, response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/clear_memory', methods=['POST'])
def clear_memory():
    try:
        response = requests.post(f"{BACKEND_URL}/clear_memory")
        return response.content, response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health')
def health():
    try:
        response = requests.get(f"{BACKEND_URL}/health")
        return response.content, response.status_code
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8501, debug=True)