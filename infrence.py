# inference_tokenizer.py
from transformers import PreTrainedTokenizerFast
import sentencepiece as spm

MODEL_PREFIX = "household_power_bpe"

# Load SentencePiece model
sp = spm.SentencePieceProcessor(model_file=f"{MODEL_PREFIX}.model")

# Wrap into Hugging Face tokenizer
tokenizer = PreTrainedTokenizerFast(tokenizer_file=None, 
                                    tokenizer_object=sp, 
                                    model_max_length=512)

# Example inference
sample_text = "DATE=16/12/2006|TIME=17:24:00|GAP=4.216|GRP=0.418|V=234.840|GI=18.400|SM1=0.000|SM2=1.000|SM3=17.000"

tokens = tokenizer.encode(sample_text)
decoded = tokenizer.decode(tokens)

print("Original:", sample_text)
print("Tokens:", tokens)
print("Decoded:", decoded)
