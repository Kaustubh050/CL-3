# Fuzzy Sets
A = {'x': 0.2, 'y': 0.7, 'z': 1.0}
B = {'x': 0.5, 'y': 0.4, 'z': 0.8}
C = {'p': 0.6, 'q': 0.9}  # Third set for second relation

# ── Basic Operations ──────────────────────
union        = {k: max(A[k], B[k]) for k in A}
intersection = {k: min(A[k], B[k]) for k in A}
difference   = {k: min(A[k], 1 - B[k]) for k in A}
complement   = {k: round(1 - A[k], 2) for k in A}

print("Union       :", union)
print("Intersection:", intersection)
print("Difference  :", difference)
print("Complement  :", complement)

# ── Relation R1: A × B ────────────────────
R1 = {}
for a in A:
    for b in B:
        R1[(a, b)] = min(A[a], B[b])

print("\nFuzzy Relation R1 (A × B):")
for k, v in R1.items():
    print(f"  {k}: {v}")

# ── Relation R2: B × C ────────────────────  ← Fixed: B's keys as first element
R2 = {}
for b in B:
    for c in C:
        R2[(b, c)] = min(B[b], C[c])

print("\nFuzzy Relation R2 (B × C):")
for k, v in R2.items():
    print(f"  {k}: {v}")

# ── Max-Min Composition: R1 ∘ R2 (A × C) ──
composition = {}
for a in A:
    for c in C:
        composition[(a, c)] = max(min(R1[(a, b)], R2[(b, c)]) for b in B)

print("\nMax-Min Composition R1 ∘ R2 (A × C):")
for k, v in composition.items():
    print(f"  {k}: {v}")