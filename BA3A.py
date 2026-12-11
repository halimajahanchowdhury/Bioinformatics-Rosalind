
def kmer_composition(text, k):
    kmers = []

    for i in range(len(text) - k + 1):
        kmers.append(text[i:i + k])

    return sorted(kmers)


k = int(input("Enter k: "))
text = input("Enter DNA string: ")

result = kmer_composition(text, k)

for kmer in result:
    print(kmer)
