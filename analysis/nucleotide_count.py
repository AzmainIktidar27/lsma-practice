def count_nucleotides(sequence):
    sequence = sequence.upper()

    counts = {}

    for base in "ATGCN":
        counts[base] = sequence.count(base)

    return counts


# Example DNA sequence
dna_sequence = "ATGNCGNNTA"

# Count nucleotides
result = count_nucleotides(dna_sequence)

print(result)