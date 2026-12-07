"""
Course : BCA - Python Libraries and Applications
Lab Sheet 1 : NumPy - Solutions (Q1 to Q28)

Run:  python lab_sheet_1_solutions.py
"""

import os
import sys
import tempfile

import numpy as np


def q(n, title):
    print(f"\n{'=' * 70}\nQ{n}. {title}\n{'=' * 70}")


# =====================================================================
# ARRAY CREATION & BASICS
# =====================================================================

# ---- Q1 ----
q(1, "Multiples of 7 between 7 and 100")
arr = np.arange(7, 101, 7)
print("Array :", arr)
print("Length:", len(arr))

# ---- Q2 ----
q(2, "4x4 array filled with 9 (no loop)")
a = np.full((4, 4), 9)
print(a)

# ---- Q3 ----
q(3, "Convert int array to float")
a = np.arange(1, 11)
print("Before:", a, "| dtype =", a.dtype)
a = a.astype(float)
print("After :", a, "| dtype =", a.dtype)
print("Verified float?", np.issubdtype(a.dtype, np.floating))

# ---- Q4 ----
q(4, "Memory size: Python list vs NumPy array")
values = list(range(1000))
py_list = values
np_arr = np.array(values)
print("sys.getsizeof(list)      :", sys.getsizeof(py_list), "bytes")
print("sys.getsizeof(np.array)  :", sys.getsizeof(np_arr), "bytes")
print("np_arr.nbytes (data only):", np_arr.nbytes, "bytes")
# Note: getsizeof(list) counts only the pointer array, not the int objects.
total_list = sys.getsizeof(py_list) + sum(sys.getsizeof(x) for x in py_list)
print("List incl. its int objects:", total_list, "bytes")

# =====================================================================
# INDEXING & SLICING
# =====================================================================

# ---- Q5 ----
q(5, "Four corner elements of a 6x6 array")
a = np.arange(1, 37).reshape(6, 6)
print(a)
corners = a[[0, 0, -1, -1], [0, -1, 0, -1]]
print("Corners:", corners)

# ---- Q6 ----
q(6, "Every third element starting from index 1")
a = np.arange(12)
print("Array :", a)
print("Result:", a[1::3])

# ---- Q7 ----
q(7, "Reverse the rows of a 5x5 array")
a = np.arange(25).reshape(5, 5)
print("Original:\n", a)
print("Reversed rows:\n", a[::-1])

# ---- Q8 ----
q(8, "Replace elements divisible by 3 with -1")
a = np.arange(1, 21)
print("Original:", a)
a[a % 3 == 0] = -1
print("Modified:", a)

# =====================================================================
# ARRAY OPERATIONS
# =====================================================================

# ---- Q9 ----
q(9, "Normalize array to range 0-1 (min-max scaling)")
a = np.array([10, 20, 30, 45, 60, 100], dtype=float)
norm = (a - a.min()) / (a.max() - a.min())
print("Original  :", a)
print("Normalized:", norm)

# ---- Q10 ----
q(10, "Transpose of a 3x3 matrix; (A.T).T == A")
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Matrix:\n", m)
print("Transpose:\n", m.T)
print("Transpose of transpose equals original?", np.array_equal(m.T.T, m))

# ---- Q11 ----
q(11, "Max value and index using np.argmax()")
rng = np.random.default_rng(42)
a = rng.integers(1, 100, size=10)
idx = np.argmax(a)
print("Array      :", a)
print("Max value  :", a[idx])
print("Index of it:", idx)

# ---- Q12 ----
q(12, "Element-wise remainder of two integer arrays")
a = np.array([10, 20, 35, 47, 59])
b = np.array([3, 6, 7, 5, 8])
print("a        :", a)
print("b        :", b)
print("a % b    :", np.mod(a, b))

# =====================================================================
# CONCATENATION & RESHAPING
# =====================================================================

# ---- Q13 ----
q(13, "Stack two 2x3 arrays into shape (2, 2, 3)")
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
s = np.stack((a, b))          # axis=0 -> shape (2, 2, 3)
print(s)
print("Shape:", s.shape)

# ---- Q14 ----
q(14, "Concatenate three unequal 1-D arrays after reshaping")
a = np.array([1, 2, 3, 4])            # 4 elements
b = np.array([5, 6, 7, 8, 9, 10])     # 6 elements
c = np.array([11, 12])                # 2 elements
# reshape each into 2 columns so they share a compatible shape
a2, b2, c2 = a.reshape(-1, 2), b.reshape(-1, 2), c.reshape(-1, 2)
print("Shapes after reshape:", a2.shape, b2.shape, c2.shape)
res = np.concatenate((a2, b2, c2), axis=0)
print(res)
print("Final shape:", res.shape)

# ---- Q15 ----
q(15, "Reshape 16 elements to 4x4 and transpose")
a = np.arange(1, 17)
m = a.reshape(4, 4)
print("4x4 matrix:\n", m)
print("np.transpose:\n", np.transpose(m))

# =====================================================================
# SPLITTING
# =====================================================================

# ---- Q16 ----
q(16, "Split (2,4,4) array into two equal parts along axis 0")
a = np.arange(32).reshape(2, 4, 4)
p1, p2 = np.split(a, 2, axis=0)
print("Part 1 shape:", p1.shape, "\n", p1)
print("Part 2 shape:", p2.shape, "\n", p2)

# ---- Q17 ----
q(17, "array_split of 17 elements into 4 parts")
a = np.arange(17)
parts = np.array_split(a, 4)
for i, p in enumerate(parts, 1):
    print(f"Part {i}: size = {p.size}, values = {p}")

# =====================================================================
# STATISTICS
# =====================================================================

# ---- Q18 ----
q(18, "Remove outliers (beyond 2 standard deviations)")
a = np.array([10, 12, 11, 13, 12, 14, 11, 95, 12, 13, -40, 10])
mean, std = a.mean(), a.std()
mask = np.abs(a - mean) <= 2 * std
print("Original   :", a)
print(f"Mean = {mean:.2f}, Std = {std:.2f}")
print("Outliers   :", a[~mask])
print("Cleaned    :", a[mask])

# ---- Q19 ----
q(19, "Student and subject averages (5x4 marks)")
marks = np.array([
    [78, 85, 90, 72],
    [65, 70, 80, 60],
    [88, 92, 95, 85],
    [55, 60, 58, 62],
    [70, 75, 72, 80],
])
print("Marks:\n", marks)
print("Each student's average :", marks.mean(axis=1))
print("Each subject's average :", marks.mean(axis=0))

# ---- Q20 ----
q(20, "Correlation coefficient with np.corrcoef()")
x = np.array([1, 2, 3, 4, 5, 6])
y = np.array([2, 4, 5, 4, 5, 7])
corr = np.corrcoef(x, y)
print("Correlation matrix:\n", corr)
print("Correlation coefficient (x, y):", round(corr[0, 1], 4))

# =====================================================================
# FILE I/O
# =====================================================================

tmp_dir = tempfile.mkdtemp()

# ---- Q21 ----
q(21, "Save/load 5x5 random ints as CSV; verify with array_equal")
rng = np.random.default_rng(1)
orig = rng.integers(0, 100, size=(5, 5))
csv_path = os.path.join(tmp_dir, "data.csv")
np.savetxt(csv_path, orig, delimiter=",", fmt="%d")
loaded = np.loadtxt(csv_path, delimiter=",", dtype=int)
print("Original:\n", orig)
print("Loaded  :\n", loaded)
print("Arrays match?", np.array_equal(orig, loaded))

# ---- Q22 ----
q(22, "Save three arrays to one .npz and list names with .files")
a1 = np.arange(5)
a2 = np.ones((2, 3))
a3 = np.arange(12).reshape(2, 3, 2)
npz_path = os.path.join(tmp_dir, "arrays.npz")
np.savez(npz_path, first=a1, second=a2, third=a3)
data = np.load(npz_path)
print("Arrays stored:", data.files)
for name in data.files:
    print(f"  {name}: shape = {data[name].shape}")

# =====================================================================
# NUMPY RANDOM MODULE
# =====================================================================

rng = np.random.default_rng(7)

# ---- Q23 ----
q(23, "Random 3x3 matrix (10-50), sort each row")
m = rng.integers(10, 51, size=(3, 3))
print("Matrix:\n", m)
print("Rows sorted:\n", np.sort(m, axis=1))

# ---- Q24 ----
q(24, "Biased coin (p=0.7) x 200 flips using Binomial")
heads = rng.binomial(n=200, p=0.7)          # one experiment of 200 flips
print("Heads:", heads, "out of 200")
print("Observed proportion of heads:", heads / 200)
# Alternative: individual flips
flips = rng.binomial(n=1, p=0.7, size=200)
print("Proportion (flip-by-flip)   :", flips.mean())

# ---- Q25 ----
q(25, "2000 Normal(0, 2) values; count outside [-4, 4]")
s = rng.normal(loc=0, scale=2, size=2000)
outside = np.sum((s < -4) | (s > 4))
print("Values outside [-4, 4]:", outside)
print("Expected (~4.55%)     :", round(0.0455 * 2000))

# ---- Q26 ----
q(26, "Poisson(lambda=5) visits/min for 60 minutes")
visits = rng.poisson(lam=5, size=60)
peak_minute = np.argmax(visits) + 1          # minutes numbered 1..60
print("Visits per minute:", visits)
print(f"Highest visits: {visits.max()} at minute {peak_minute}")
try:
    import matplotlib
    matplotlib.use("Agg")                    # remove this line to show window
    import matplotlib.pyplot as plt

    plt.figure(figsize=(9, 4))
    plt.plot(range(1, 61), visits, marker="o")
    plt.scatter(peak_minute, visits.max(), color="red", zorder=3,
                label=f"Peak: minute {peak_minute}")
    plt.xlabel("Minute")
    plt.ylabel("Visits")
    plt.title("Website visits per minute (Poisson, λ=5)")
    plt.legend()
    plt.savefig(os.path.join(tmp_dir, "visits.png"))
    print("Plot saved (use plt.show() to display it interactively).")
except ImportError:
    print("matplotlib not installed - skipping plot.")

# ---- Q27 ----
q(27, "Survey with Multinomial: 200 respondents, p=[0.5, 0.3, 0.2]")
counts = rng.multinomial(200, [0.5, 0.3, 0.2])
for i, c in enumerate(counts, 1):
    print(f"Product {i}: {c}")
print("Total:", counts.sum())

# ---- Q28 ----
q(28, "Shuffle deck of 52 cards and deal 5-card hand")
deck = rng.permutation(np.arange(1, 53))
hand = deck[:5]
print("Hand:", hand)
print("Cards remaining in deck:", len(deck) - 5)

print("\nAll 28 programs executed successfully.")
