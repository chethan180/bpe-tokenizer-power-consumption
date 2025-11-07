# train_tokenizer.py
import sentencepiece as spm

# Input: preprocessed BPE-ready corpus
INPUT_FILE = "household_power_corpus.txt"
MODEL_PREFIX = "household_power_bpe"
VOCAB_SIZE = 8000  # >5000 tokens
MODEL_TYPE = "bpe"

# Train the tokenizer
spm.SentencePieceTrainer.train(
    input=INPUT_FILE,
    model_prefix=MODEL_PREFIX,
    vocab_size=VOCAB_SIZE,
    model_type=MODEL_TYPE,
    character_coverage=1.0,
    pad_id=0,
    unk_id=1,
    bos_id=2,
    eos_id=3,
)

print(f"Tokenizer trained and saved as {MODEL_PREFIX}.model and {MODEL_PREFIX}.vocab")
