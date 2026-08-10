import math

D1_VECTOR = [0.42, 0.11, -0.05, 0.33, 0.20]  # sports reference sentence
D2_VECTOR = [-0.10, 0.45, 0.30, -0.02, 0.15]  # food reference sentence

def cosine_similarity(vec_a, vec_b):
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))

    magnitude_d1 = math.sqrt(sum(a ** 2 for a in vec_a))
    magnitude_d2 = math.sqrt(sum(b ** 2 for b in vec_b))

    cosine_similarity = dot_product / (magnitude_d1 * magnitude_d2)
    return cosine_similarity

def classify_sentence(vector, d1_vector=D1_VECTOR, d2_vector=D2_VECTOR, threshold=0.2):
    similarity_d1 = cosine_similarity(vector, d1_vector)
    similarity_d2 = cosine_similarity(vector, d2_vector)

    if similarity_d1 > similarity_d2 + threshold:
        return ("sports", f"{similarity_d1:.4f}", f"{similarity_d2:.4f}")
    elif similarity_d2 > similarity_d1 + threshold:
        return ("food", f"{similarity_d1:.4f}", f"{similarity_d2:.4f}")
    else:
        return ("neutral", f"{similarity_d1:.4f}", f"{similarity_d2:.4f}")

if __name__ == "__main__":
    test_sentences = {
        "Let's play football": [0.39, 0.09, -0.04, 0.30, 0.18],
        "I am feeling really hungry": [-0.08, 0.40, 0.28, -0.01, 0.12],
        "Dhanbad is in East India": [0.10, 0.27, -0.21, -0.06, -0.17],
    }
    for sentence, vec in test_sentences.items():
        print(sentence, "->", classify_sentence(vec))
