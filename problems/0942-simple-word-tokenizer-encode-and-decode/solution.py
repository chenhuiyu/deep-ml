import re

def encode(text, vocab):
    tokens = re.split(r"""([,.:;?_!"()']|--|\s)""", text)
    tokens = [t.strip() for t in tokens if t.strip()]
    ids = [vocab[t] for t in tokens]
    return ids

def decode(ids, vocab):
    inverse_vocab = {}
    for token,idx in vocab.items():
        inverse_vocab[idx]=token
    text = []
    for i in ids:
        text.append(inverse_vocab[i])
    text = " ".join(text)
    text = re.sub(r"""\s+([,.?!"()'])""", r"\1", text)
    return text