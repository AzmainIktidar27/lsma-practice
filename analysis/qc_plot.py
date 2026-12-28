read_counts = [120, 0, 85, 240, 60]
filtered = [c for c in read_counts if c > 0]
print(filtered)