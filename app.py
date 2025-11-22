from flask import Flask, render_template, request, jsonify, url_for
from werkzeug.utils import secure_filename
import os
import pandas as pd
from inference import infer_from_file, convert_bytes_to_numpy
import uuid
import numpy as np

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

scan_results = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan_files():
    files = request.files.getlist("files[]") or request.files.getlist("files")
    if not files:
        return jsonify({"error": "Không có file nào được upload!"}), 400

    results = []
    for f in files:
        filename = secure_filename(f.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        f.save(path)

        try:
            ext = os.path.splitext(filename)[1].lower()

            # Case 1: file .npy → đọc trực tiếp
            if ext == ".npy":
                conf, label = infer_from_file(path)

            # Case 2: file .bytes → chuyển đổi rồi scan
            elif ext == ".bytes":
                seq = convert_bytes_to_numpy(path)
                npy_path = path + ".npy"
                np.save(npy_path, seq)
                conf, label = infer_from_file(npy_path)

            # Trường hợp khác → từ chối
            else:
                return jsonify({"error": "Chỉ hỗ trợ file .npy và .bytes!"}), 400

            # Normalize conf as float
            try:
                conf_value = float(conf)
            except:
                conf_value = 0.0  # fallback nếu không chuyển được

            results.append({
                "file": filename,
                "label": label,
                "confidence": f"{conf_value:.2%}"
            })
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    rid = str(uuid.uuid4())
    scan_results[rid] = results

    return jsonify({"result_url": url_for('show_results', rid=rid)}), 200

@app.route('/results/<rid>')
def show_results(rid):
    results = scan_results.get(rid)
    if not results:
        return "Không tìm thấy kết quả!", 404
    return render_template("result.html", results=results)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True)
