# compute_stats.py
from sentencepiece import SentencePieceProcessor

MODEL_FILE = "household_power_bpe.model"
CORPUS_FILE = "household_power_corpus.txt"

# Load tokenizer
sp = SentencePieceProcessor(model_file=MODEL_FILE)

# Read corpus
lines = open(CORPUS_FILE).read().splitlines()

# Character count
char_count = sum(len(line) for line in lines)

# BPE token count
bpe_count = sum(len(sp.encode(line, out_type=str)) for line in lines)

compression_ratio = char_count / bpe_count
total_tokens = len(sp)

print(f"Compression ratio: {compression_ratio:.2f}")
print(f"Total token count in tokenizer: {total_tokens}")
