# inference_tokenizer.py
import sentencepiece as spm

MODEL_PREFIX = "household_power_bpe"

# Load SentencePiece model
sp = spm.SentencePieceProcessor(model_file=f"{MODEL_PREFIX}.model")

# Example inference
sample_text = "DATE=16/12/2006|TIME=17:24:00|GAP=4.216|GRP=0.418|V=234.840|GI=18.400|SM1=0.000|SM2=1.000|SM3=17.000"

tokens = sp.encode(sample_text, out_type=int)
token_strings = sp.encode(sample_text, out_type=str)
decoded = sp.decode(tokens)

print("Original:", sample_text)
print("Token IDs:", tokens)
print("Token Strings:", token_strings)
print("Decoded:", decoded)
