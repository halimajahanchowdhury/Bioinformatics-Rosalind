import random
from collections import Counter

def score(motifs):
    """Sum over columns of (number of motifs - count of the most common base)."""
    total = 0
    for column in zip(*motifs):                  # zip(*motifs) walks column by column
        most_common_count = Counter(column).most_common(1)[0][1]
        total += len(motifs) - most_common_count
    return total

def profile_with_pseudocounts(motifs):
    """Return a profile: a list of dicts, one per column, mapping base -> probability.
    Every count starts at 1 (pseudocount) so no probability is ever zero."""
    k = len(motifs[0])
    profile = []
    for j in range(k):
        counts = {base: 1 for base in "ACGT"}     # pseudocounts
        for motif in motifs:
            counts[motif[j]] += 1
        total = len(motifs) + 4                   # t motifs + 4 pseudocounts
        profile.append({base: counts[base] / total for base in "ACGT"})
    return profile

def kmer_probability(kmer, profile):
    """Probability of a k-mer under a profile = product of its per-position probabilities."""
    p = 1.0
    for j, base in enumerate(kmer):
        p *= profile[j][base]
    return p

def profile_most_probable_kmer(text, k, profile):
    """Scan every k-mer in text and return the one with the highest probability
    (the first one wins in case of ties)."""
    best_kmer, best_p = text[:k], -1.0
    for i in range(len(text) - k + 1):
        kmer = text[i:i + k]
        p = kmer_probability(kmer, profile)
        if p > best_p:
            best_kmer, best_p = kmer, p
    return best_kmer

def randomized_motif_search(dna, k, t):
    """One run of RandomizedMotifSearch, from a random start until it stops improving."""
    # Step 1: a random k-mer from every string
    motifs = []
    for seq in dna:
        start = random.randint(0, len(seq) - k)
        motifs.append(seq[start:start + k])
    best_motifs = motifs
    while True:
        # Step 2: build a profile from the current motifs
        profile = profile_with_pseudocounts(motifs)
        # Step 3: the most probable k-mer in each string becomes the new motif
        motifs = [profile_most_probable_kmer(seq, k, profile) for seq in dna]
        # Step 4: keep going only while the score improves
        if score(motifs) < score(best_motifs):
            best_motifs = motifs
        else:
            return best_motifs

def repeated_randomized_motif_search(dna, k, t, runs=1000):
    """Run RandomizedMotifSearch many times and keep the lowest-scoring result."""
    best = None
    for _ in range(runs):
        motifs = randomized_motif_search(dna, k, t)
        if best is None or score(motifs) < score(best):
            best = motifs
    return best


# ---- Terminal input ----

print("Enter Rosalind dataset (press Enter twice when finished):")

lines = []

while True:
    line = input()
    if line == "":
        break
    lines.append(line.strip())

k, t = map(int, lines[0].split())
dna = lines[1:1 + t]

random.seed(0)

result = repeated_randomized_motif_search(dna, k, t, runs=1000)

print("\n".join(result))