def tokenise_and_flag(sentence: str, vocab: dict, max_length: int) -> list:

    words=sentence.split()
    tokens=[vocab.get(word, 0) for word in words]
    
    if len(tokens) > max_length:
        tokens = tokens[:max_length]

    if len(tokens) < max_length:
        tokens.extend([1] * (max_length-len(tokens)))

    return tokens
    
if __name__ == "__main__":
    vocab = {
        "the": 100, "cat": 202, "sat": 305,
        "on": 410, "mat": 517, "a": 623, "dog": 730
    }
    print(tokenise_and_flag("the cat sat on the mat", vocab, 7))
    print(tokenise_and_flag("a dog ran fast", vocab, 7))
    print(tokenise_and_flag("the cat sat on the mat a dog", vocab, 7))
