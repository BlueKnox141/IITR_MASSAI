import math

D1_VEC=[0.42, 0.11, -0.05, 0.33, 0.20]
D2_VEC=[-0.10, 0.45, 0.30, -0.02, 0.15]

def cosine_similarity(vec_1, vec_2):
    dot_product=sum(a*b for a,b in zip(vec_1, vec_2))
    magnitude_1=math.sqrt(sum(a**2 for a in vec_1))
    magnitude_2=math.sqrt(sum(b**2 for b in vec_2))
    similarity=dot_product/(magnitude_1*magnitude_2)
    return similarity

def compute_similarity(vec, D1=D1_VEC, D2=D2_VEC, threshold=0.2):
    if cosine_similarity(vec, D1) >= (threshold+cosine_similarity(vec, D2)):
        return ('sport', f"{cosine_similarity(vec, D1):.4f}", f"{cosine_similarity(vec, D2):.4f}")
    elif cosine_similarity(vec, D2) >= (threshold+cosine_similarity(vec, D1)):
        return ('food', f"{cosine_similarity(vec, D1):.4f}", f"{cosine_similarity(vec, D2):.4f}")
    else:
        return ('neutral', f"{cosine_similarity(vec, D1):.4f}", f"{cosine_similarity(vec, D2):.4f}")

test_sentences={
    "Let's play football": [0.39, 0.09, -0.04, 0.30, 0.18],
    "I am feeling really hungry": [-0.08, 0.40, 0.28, -0.01, 0.12],
    "Dhanbad is in East India": [0.10, 0.27, -0.21, -0.06, -0.17],
}
for sentence, vec in test_sentences.items():
    print(sentence,"->",compute_similarity(vec))
  