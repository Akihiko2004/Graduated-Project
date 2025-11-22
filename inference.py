import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np


VOCAB_SIZE = 257
PAD_IDX = 256
EMBED_DIM = 128
HIDDEN_SIZE = 256
NUM_LAYERS = 2
NUM_CLASSES = 9
BIDIRECTIONAL = True
DROPOUT = 0.3

CLASSES = [
    "Ramnit", "Lollipop", "Kelihos_ver3", "Vundo",
    "Simda", "Tracur", "Kelihos_ver1", "Obfuscator.ACY", "Gatak"
]

class MalwareLSTM(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(VOCAB_SIZE, EMBED_DIM, padding_idx=PAD_IDX)
        self.lstm = nn.LSTM(
            EMBED_DIM, HIDDEN_SIZE, NUM_LAYERS,
            batch_first=True, bidirectional=BIDIRECTIONAL,
            dropout=DROPOUT if NUM_LAYERS > 1 else 0.0
        )
        self.dropout = nn.Dropout(DROPOUT)
        self.fc = nn.Linear(HIDDEN_SIZE * (2 if BIDIRECTIONAL else 1), NUM_CLASSES)

    def forward(self, x):
        emb = self.embedding(x)
        _, (h_n, _) = self.lstm(emb)
        D = 2 if BIDIRECTIONAL else 1
        h_n = h_n.view(NUM_LAYERS, D, x.size(0), HIDDEN_SIZE)
        last = h_n[-1]
        last = torch.cat([last[0], last[1]], dim=1) if BIDIRECTIONAL else last[0]
        return self.fc(self.dropout(last))


def load_model(weight_path="models/best_lstm.pth"):
    model = MalwareLSTM()
    state = torch.load(weight_path, map_location="cpu")
    model.load_state_dict(state)
    model.eval()
    return model


model = load_model()


def infer_from_file(file_path):
    try:
        seq = np.load(file_path, allow_pickle=False)

        if isinstance(seq, np.lib.npyio.NpzFile):
            raise ValueError("File .npz không được hỗ trợ!")

        if not isinstance(seq, np.ndarray):
            raise ValueError("File không phải numpy array!")

        if seq.ndim != 1:
            raise ValueError("Vector phải là 1D!")

        if len(seq) != 2000:
            raise ValueError("Vector phải dài 2000!")

    except Exception:
        raise ValueError("File tải lên không phải .npy hợp lệ!")

    x = torch.tensor(seq, dtype=torch.long).unsqueeze(0)

    with torch.no_grad():
        logits = model(x)
        probs = F.softmax(logits, dim=1)
        conf, pred = probs.max(dim=1)
        return float(conf.item()), CLASSES[pred.item()]


PAD_IDX = 256
MAX_LEN = 2000
UNK_IDX = 255


def convert_bytes_to_numpy(file_path, max_len=MAX_LEN):
    tokens = []
    with open(file_path, "r", errors="ignore") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) <= 1:
                continue
            for tok in parts[1:]:
                if tok == "??":
                    val = UNK_IDX
                else:
                    try:
                        val = int(tok, 16)
                    except:
                        val = UNK_IDX
                tokens.append(val)

    seq = np.array(tokens[:max_len], dtype=np.int32)
    if len(seq) < max_len:
        pad_len = max_len - len(seq)
        seq = np.concatenate([seq, np.full(pad_len, PAD_IDX, dtype=np.int32)])

    return seq
