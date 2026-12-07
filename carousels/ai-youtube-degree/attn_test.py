import numpy as np
T, C = 8, 16
q, k, v = (np.random.randn(T, C) for _ in range(3))
wei = q @ k.T / np.sqrt(C)
wei[np.triu_indices(T, 1)] = -np.inf   # no peeking ahead
wei = np.exp(wei - wei.max(1, keepdims=True))
wei /= wei.sum(1, keepdims=True)
out = wei @ v                          # self-attention
