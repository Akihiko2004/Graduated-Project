import numpy as np

def extract_features_from_file(filepath):
    max_len = 4096
    PAD = 256  # khớp với padding_idx

    with open(filepath, "rb") as f:
        data = f.read(max_len)

    arr = np.frombuffer(data, dtype=np.uint8)

    if arr.size < max_len:
        pad_len = max_len - arr.size
        padding = np.full(pad_len, PAD, dtype=np.uint8)
        arr = np.concatenate([arr, padding])

    return arr.astype(np.int64)  # output (4096,)
