# Raw-text convertor -> Tokenized data + Vocab table using collections.Counter ()

import string
from collections import Counter
import tiktoken

scope = int(input("How many text files? :"))

"""Variables we will need, no need to insert 
them in the scope/read file loop (Main loop)"""

table = str.maketrans(string.punctuation, " " * len(string.punctuation))
enc = tiktoken.get_encoding("o200k_base")
vocab_table = Counter()

# MAIN LOOP
for i in range(scope):
    filename = input(f"enter file path {i+1}:")

    with open(filename, "r", encoding="utf-8") as r:
        text = r.read()
    print(f"Sample {i + 1}: {text}") # small verification step
    #LOWERCASE TEXT
    lower = text.casefold()
    print(f"Lowercased: {lower}")
    #STRIP PUNCTUATION
    pct_clean = lower.translate(table)
    print(f"Punctuation clean: {pct_clean}")
    #CLEAN WHITESPACES
    split_whitesp = pct_clean.split()
    cln_whitesp = " ".join(split_whitesp)
    # ENCODE WITH THE TIKTOKEN TOKENIZER
    word_tokens = []
    for word in split_whitesp:
        tokens = enc.encode(word) # also with tokens = enc.encode_batch(split_whitesp)
        word_tokens.append(tokens) # SAVE ENCODED TEXT AS TOKENS
    print(word_tokens)
    #SAVE FINAL FILES AS .TXT
    with open(f"ready: {i+1}.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(split_whitesp))
    break

    #ADD FINAL RESULT OF EACH FILE TO THE VOCABULARY TABLE (FOR THE VOCAB MAP USING COLLECTOR.COUNTER())

    vocab_table.update(split_whitesp)

word_to_id = {"<unk>": 0}
for idx, (word, count) in enumerate(vocab_table.most_common(), start=1):
        word_to_id[word] = idx

    




