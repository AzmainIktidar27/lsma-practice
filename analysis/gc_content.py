def prepare_sequence(sequence):
    sequence = sequence.upper()

    if not sequence:
        raise ValueError("Sequence cannot be empty.")

    # Check for invalid nucleotides
    invalid = set(sequence) - set("ATGCN")

    if invalid:
        raise ValueError(f"Invalid nucleotide(s): {invalid}")

    # Remove ambiguous N bases
    valid_sequence = sequence.replace("N", "")

    if not valid_sequence:
        raise ValueError("Sequence contains no valid nucleotides.")

    return sequence, valid_sequence


def calculate_gc_content(sequence):
    sequence, valid_sequence = prepare_sequence(sequence)

    gc_count = sequence.count("G") + sequence.count("C")

    return (gc_count / len(valid_sequence)) * 100


def calculate_at_content(sequence):
    sequence, valid_sequence = prepare_sequence(sequence)

    at_count = sequence.count("A") + sequence.count("T")

    return (at_count / len(valid_sequence)) * 100


# Example DNA sequence
dna_sequence = "ATGNCGNNTA"

# Calculate GC and AT content
gc = calculate_gc_content(dna_sequence)
at = calculate_at_content(dna_sequence)

print(f"GC content: {gc:.2f}%")
print(f"AT content: {at:.2f}%")


