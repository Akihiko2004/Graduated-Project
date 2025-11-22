# 🔥 AI Malware Scanner – Graduation Thesis Project
### **Deep Learning–based Malware Classification using LSTM/RNN + Web Interface (Flask)**

---

## 📌 **Overview**

This project is a complete malware detection system built for a graduation thesis.

It includes:

- A deep learning model (LSTM/RNN) trained on the Microsoft Malware Classification dataset  
- A modern web-based scanner using Flask  
- Support for scanning both:
  - **.npy** feature vectors (preprocessed feature format)  
  - **.bytes** raw hex dumps (auto-converted into `.npy` before inference)  
- Real-time prediction with malware family classification  
- Full reproduction of the original preprocessing pipeline used during training  

---

## 🚀 **Features**

### 🧠 **1. Deep Learning Malware Detection**
- Model trained on **9 malware families**:
  - Ramnit, Lollipop, Kelihos_ver3, Vundo, Simda, Tracur, Kelihos_ver1, Obfuscator.ACY, Gatak  
- LSTM/RNN architecture with:
  - Embedding layer  
  - Bidirectional LSTM  
  - Fully connected classifier  

### 🖥️ **2. Web-based Malware Scanner (Flask)**
- Clean UI for uploading and scanning files  
- Displays:
  - Predicted malware family  
  - Confidence score  
  - Per-file result pages  

### 📄 **3. Dual File-Type Support**
- **.npy** files → Direct inference  
- **.bytes** files → Automatically converted into `.npy` (same preprocessing as training data)

---

## 📦 **Project Structure**

├── app.py # Flask web app  
├── inference.py # Model loading + preprocessing + prediction logic  
├── models/  
│ └── best_lstm.pth # Trained model weights  
├── templates/  
│ ├── index.html # Upload UI  
│ └── result.html # Result page  
├── uploads/ # Temporary uploaded files  
└── README.md  

## 🔧 **Installation**

```bash
git clone https://github.com/Akihiko2004/Graduated-Project
cd Graduated-Project
pip install -r requirements.txt
```

## ▶️ Run the Web App
```bash
python app.py
```

The scanner will start at:
http://127.0.0.1:5000/
