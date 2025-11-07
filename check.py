from sentencepiece import SentencePieceProcessor

sp = SentencePieceProcessor(model_file="household_power_bpe.model")

lines = open("household_power_corpus.txt").read().splitlines()
char_count = sum(len(line) for line in lines)
bpe_count = sum(len(sp.encode(line, out_type=str)) for line in lines)

compression_ratio = char_count / bpe_count
print("Compression ratio:", compression_ratio)
