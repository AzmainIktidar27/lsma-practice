def calculate_gc_content(sequence):
    sequence = sequence.upper()

    if not sequence:
        raise ValueError("Sequence cannot be empty.")

    # Check for invalid nucleotides
    invalid = set(sequence) - set("ATGCN")
    if invalid:
        raise ValueError(f"Invalid nucleotide(s): {invalid}")

    # Count only unambiguous nucleotides
    total_bases = sum(sequence.count(base) for base in "ATGC")

    if total_bases == 0:
        raise ValueError("Sequence contains no valid nucleotides.")

    # Count G and C
    gc_count = sequence.count("G") + sequence.count("C")

    # Calculate GC percentage
    gc_percentage = (gc_count / total_bases) * 100

    return gc_percentage


# Example DNA sequence
dna_sequence = "ATGNCGNNTA"

# Calculate GC content
result = calculate_gc_content(dna_sequence)

print(f"GC content: {result:.2f}%")
