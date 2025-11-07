import sentencepiece as spm

spm.SentencePieceTrainer.Train(
    "--input=household_power_corpus.txt "
    "--model_prefix=household_power_bpe "
    "--vocab_size=8000 "
    "--model_type=bpe "
    "--character_coverage=1.0"
)
print("Trained household_power_bpe.model and .vocab")