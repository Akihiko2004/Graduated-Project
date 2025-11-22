🔥 AI Malware Scanner – Graduation Thesis Project

Deep Learning–based Malware Classification using LSTM/RNN + Web Interface (Flask)

📌 Overview

This project is a complete malware detection system built for a graduation thesis.
It includes:

A deep learning model (LSTM/RNN) trained on the Microsoft Malware Classification dataset

A modern web-based scanner using Flask

Support for scanning both:

.npy feature vectors (preprocessed dataset format)

.bytes raw hex dumps (auto–converted to .npy before inference)

Real-time prediction with malware family classification

The system reproduces the exact preprocessing pipeline used during training to ensure accuracy and consistency.

🚀 Features
✔ 1. Deep Learning Malware Detection

Model trained on 9 malware families:

Ramnit

Lollipop

Kelihos_ver3

Vundo

Simda

Tracur

Kelihos_ver1

Obfuscator.ACY

Gatak

Using:

Input vector length: 2000 bytes

Embedding → LSTM (Bi-directional) → Dense → Classification

✔ 2. Web-based Scanner (Flask UI)

Drag & drop interface

Multiple file upload

Loading indicator

Automatic redirect to result page

Result table with confidence scores

Hacker-style dark theme for interface aesthetics

✔ 3. Smart File Handling

Supports two types of inputs:

1) .npy files

Directly loaded

Must be 1D vector of length = 2000

2) .bytes files

Automatically parsed:

Converts hex sequences → integer tokens

Fills missing length with PAD_IDX=256

Produces vector of size 2000

Prevents unsafe formats:

Blocks .npz, Pickle objects, corrupted files

🧠 Model Architecture
Embedding (VOCAB_SIZE=257, EMBED_DIM=128)
↓
Bi-LSTM (HIDDEN_SIZE=256, NUM_LAYERS=2)
↓
Dropout(0.3)
↓
Fully Connected Layer (→ 9 classes)
↓
Softmax


Model file:

/models/best_lstm.pth

📂 Project Structure
📦 project  
│── app.py                 # Flask server  
│── inference.py           # Model inference + preprocessing  
│── templates/             
│    ├── index.html        # Upload UI  
│    └── result.html       # Result table UI  
│── models/                
│    └── best_lstm.pth     # Trained model weights  
│── uploads/               # Temporary uploaded files  
│── README.md              # Project documentation  

⚙️ Installation
1. Install dependencies
pip install -r requirements.txt


Required libraries:

torch

numpy

flask

pandas

werkzeug

▶️ Run the System
python app.py


System will start at:

http://127.0.0.1:5000


Open it in your browser.

📌 API Behavior
POST /scan

Uploads files and returns JSON:

{
  "result_url": "/results/<scan_id>"
}

GET /results/<scan_id>

Renders result table:

filename

predicted malware family

confidence score

🛡 Error Handling

System gracefully handles:

Invalid .npy shape

Pickled .npy files

.npz archives

Wrong extensions

Corrupted .bytes files

Missing hex tokens

Unicode/encoding errors

All error responses return consistent JSON:

{ "error": "Description here" }

📊 Training Dataset

Microsoft Malware Classification Challenge (BIG 2015)

Input: .bytes raw hex files

Converted to numpy arrays (2000-length vectors)

Train/val split: 80/20

Evaluation metrics: Accuracy, Precision, Recall, F1-score

📈 Model Performance (Summary)

Stable prediction across all 9 malware classes

Confidence scores show strong separation between classes

Inference time: 0.3s – 1.1s per file on CPU

Robust against malformed inputs

💡 Future Improvements

Transformer-based malware detection

GPU acceleration

Support for .exe PE parsing

Multi-file batch scanning

Export to PDF report

VirusTotal integration

Docker deployment (Nginx + Gunicorn)
