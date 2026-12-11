import random
from collections import Counter

def score(motifs):
    total = 0
    for column in zip(*motifs):
        most_common_count = Counter(column).most_common(1)[0][1]
        total += len(motifs) - most_common_count
    return total


def profile_with_pseudocounts(motifs):
    k = len(motifs[0])
    profile = []

    for j in range(k):
        counts = {base: 1 for base in "ACGT"}

        for motif in motifs:
            counts[motif[j]] += 1

        total = len(motifs) + 4
        profile.append({
            base: counts[base] / total for base in "ACGT"
        })

    return profile


def kmer_probability(kmer, profile):
    p = 1.0

    for j, base in enumerate(kmer):
        p *= profile[j][base]

    return p



def profile_random_kmer(text, k, profile):
    """Choose a k-mer from text at random, weighted by its profile probability."""
    kmers = [text[i:i + k] for i in range(len(text) - k + 1)]
    weights = [kmer_probability(kmer, profile) for kmer in kmers]
    # random.choices normalizes the weights, so they do not need to sum to 1
    return random.choices(kmers, weights=weights, k=1)[0]

def gibbs_sampler(dna, k, t, n):
    """One run of GibbsSampler with n iterations."""
    # Random starting motifs
    motifs = []
    for seq in dna:
        start = random.randint(0, len(seq) - k)
        motifs.append(seq[start:start + k])
    best_motifs = motifs[:]
    best_score = score(best_motifs)

    for _ in range(n):
        i = random.randrange(t)                            # the string whose motif we replace
        others = motifs[:i] + motifs[i + 1:]               # every motif except motif i
        profile = profile_with_pseudocounts(others)        # profile built without motif i
        motifs[i] = profile_random_kmer(dna[i], k, profile)  # weighted random replacement
        s = score(motifs)
        if s < best_score:                                 # remember the best set seen so far
            best_motifs, best_score = motifs[:], s
    return best_motifs

def repeated_gibbs_sampler(dna, k, t, n, starts=20):
    """Run the Gibbs sampler from several random starts and keep the best result."""
    best = None
    for _ in range(starts):
        motifs = gibbs_sampler(dna, k, t, n)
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

k, t, n = map(int, lines[0].split())
dna = lines[1:1 + t]

random.seed(1)

result = repeated_gibbs_sampler(dna, k, t, n)


print("\n".join(result))