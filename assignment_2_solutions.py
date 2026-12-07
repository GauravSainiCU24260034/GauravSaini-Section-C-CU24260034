"""
Course : BCA - Python Libraries and Applications
Assignment 2 : NumPy - Solutions (Q1 to Q20)

Run:  python assignment_2_solutions.py
(Theory answers are written as comments / docstrings; programs are runnable.)
"""

import numpy as np


def q(n, title):
    print(f"\n{'=' * 70}\nQ{n}. {title}\n{'=' * 70}")


# =====================================================================
# SECTION A - SHORT / MCQ-STYLE QUESTIONS (Q1 - Q10)
# (The options were not given in the sheet, so the correct answer is stated.)
# =====================================================================

"""
Q1.  The core object used by NumPy to store data is called a  ->  ndarray
     (N-dimensional array).

Q2.  Function that converts a Python list into a NumPy array  ->  np.array()

Q3.  Attribute that returns the number of dimensions            ->  ndim
     (e.g. arr.ndim)

Q4.  np.concatenate() is used to  ->  join two or more arrays along an
     EXISTING axis (e.g. axis=0 for rows, axis=1 for columns).

Q5.  np.random.permutation() returns an array whose elements are  ->
     the same elements in a randomly shuffled order (a shuffled COPY;
     if an integer n is given, it returns a shuffled arange(n)).
     The original array is not modified.

Q6.  Output of np.arange(1, 10, 3)  ->  [1 4 7]

Q7.  arr = np.array([10, 20, 30, 40, 50]);  arr[1:3]  ->  [20 30]
     (start index 1 included, stop index 3 excluded)

Q8.  12 elements -> a reshape is possible only if rows x columns = 12.
     Possible    : (3, 4), (4, 3), (2, 6), (6, 2), (1, 12), (2, 2, 3)
     NOT possible: (5, 3), (4, 4), (5, 2) ... any shape whose product != 12.
     (Choose the option whose product is not 12.)

Q9.  Best reason for using NumPy for one lakh temperature readings ->
     a NumPy array stores same-type values in one contiguous block of
     memory and supports vectorized operations (mean, sum etc.) in fast
     compiled C code, so it uses far less memory and is much faster than
     a Python list that needs a loop over separate Python objects.

Q10. To build a 3 x 4 array of random integers and store it on disk ->
         1) create it : arr = np.random.randint(0, 100, size=(3, 4))
         2) save it   : np.save("arr.npy", arr)     (or np.savetxt for text)
     (optional 3) load it back: np.load("arr.npy")
"""

q(6, "np.arange(1, 10, 3)")
print(np.arange(1, 10, 3))

q(7, "arr[1:3]")
arr = np.array([10, 20, 30, 40, 50])
print(arr[1:3])

q(10, "Build 3x4 random ints and store on disk")
a = np.random.randint(0, 100, size=(3, 4))
np.save("arr10.npy", a)
print(a)
print("Reloaded equals original?", np.array_equal(a, np.load("arr10.npy")))


# =====================================================================
# SECTION B - SHORT ANSWER / PROGRAMS
# =====================================================================

q(11, "Define NumPy array, advantages, indexing and slicing")
"""
DEFINITION
A NumPy array (ndarray) is a fixed-size, N-dimensional, homogeneous
(same data type) container of elements stored in contiguous memory.

TWO ADVANTAGES OVER A PYTHON LIST
1. Speed  - vectorized operations run in compiled C code, no Python loops.
2. Memory - elements are stored compactly with one data type, so less memory.
   (Also: supports broadcasting and many built-in mathematical functions.)

INDEXING  - accessing a single element by its position (starts at 0,
            negative index counts from the end).
SLICING   - extracting a part of an array using start:stop:step
            (stop is excluded).
"""
a = np.array([10, 20, 30, 40, 50])
print("Indexing a[2]   :", a[2])
print("Indexing a[-1]  :", a[-1])
print("Slicing a[1:4]  :", a[1:4])
print("Slicing a[::2]  :", a[::2])
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2-D indexing m[1, 2]  :", m[1, 2])
print("2-D slicing m[:2, 1:] :\n", m[:2, 1:])

q(12, "1-D array of five numbers: mean, max, min")
a = np.array([12, 45, 7, 30, 21])
print("Array:", a)
print("Mean :", a.mean())
print("Max  :", a.max())
print("Min  :", a.min())

q(13, "Reshaping vs Splitting")
"""
RESHAPING : changes the SHAPE (rows/columns/dimensions) of an array without
            changing its data or number of elements. Output is ONE array.
SPLITTING : divides ONE array into SEVERAL smaller sub-arrays.
            Output is a LIST of arrays.
"""
a = np.arange(1, 9)
r = a.reshape(2, 4)
print("Reshape (8,) -> (2,4):\n", r)
s = np.split(a, 2)
print("Split into 2 parts   :", s)

q(14, "Why NumPy for one lakh numeric readings")
"""
1. Faster  : vectorized operations on 1,00,000 values run in optimized C
             code; a list needs a slow Python loop.
2. Memory  : a NumPy array stores raw numbers of one dtype (e.g. 8 bytes
             each); a list stores a pointer to a separate Python object for
             every value, which uses much more memory.
3. Functions: built-in mean, sum, std, sort, etc. work directly.
4. Storage : easy to save/load in compact binary form (.npy).
"""
import time

n = 100_000
lst = list(range(n))
arr = np.arange(n)
t = time.time(); sum(x * 2 for x in lst); t_list = time.time() - t
t = time.time(); arr * 2; t_np = time.time() - t
print(f"List time : {t_list:.6f} s")
print(f"NumPy time: {t_np:.6f} s")

q(15, "Ten random marks (0-100): save and load")
marks = np.random.randint(0, 101, size=10)
np.save("marks.npy", marks)
loaded = np.load("marks.npy")
print("Generated:", marks)
print("Loaded   :", loaded)
print("Same?    :", np.array_equal(marks, loaded))

# =====================================================================
# SECTION C - LONG ANSWER
# =====================================================================

q(16, "NumPy: creation, indexing, slicing, basic operations")
"""
NumPy (Numerical Python) is a Python library for fast numerical computing.
Its main object is the ndarray; it provides mathematical, statistical,
linear-algebra and random-number functions.

ARRAY CREATION: np.array(), np.zeros(), np.ones(), np.arange(),
                np.linspace(), np.full(), np.eye(), np.random.rand()
INDEXING      : a[i] for 1-D, a[i, j] for 2-D
SLICING       : a[start:stop:step], m[row_slice, col_slice]
OPERATIONS    : element-wise + - * / **, comparison, aggregate functions
                (sum, mean, max), broadcasting.
"""
# 1-D
a = np.array([1, 2, 3, 4, 5])
print("1-D array       :", a)
print("zeros / ones    :", np.zeros(3), np.ones(3))
print("arange / linspace:", np.arange(0, 10, 2), np.linspace(0, 1, 5))
print("a[0], a[-1]     :", a[0], a[-1])
print("a[1:4]          :", a[1:4])
b = np.array([10, 20, 30, 40, 50])
print("a + b :", a + b, "| a * b :", a * b, "| a ** 2 :", a ** 2)
print("sum / mean :", a.sum(), a.mean())

# 2-D
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2-D array:\n", m)
print("m[1, 1]      :", m[1, 1])
print("m[:, 0] (col):", m[:, 0])
print("m[0:2, 1:3]  :\n", m[0:2, 1:3])
print("m + 10:\n", m + 10)
print("m * m (element-wise):\n", m * m)
print("m @ m (matrix mult.):\n", m @ m)
print("Column sums:", m.sum(axis=0), "| Row sums:", m.sum(axis=1))

q(17, "Statistical operations: mean, median, std, sum")
"""
Common statistical functions: np.mean(), np.median(), np.std(), np.var(),
np.sum(), np.min(), np.max(), np.percentile(), np.corrcoef(), np.cumsum().
The axis argument gives column-wise (axis=0) or row-wise (axis=1) results.
"""
a = np.array([4, 8, 15, 16, 23, 42])
print("Array             :", a)
print("Mean              :", np.mean(a))
print("Median            :", np.median(a))
print("Standard deviation:", round(float(np.std(a)), 4))
print("Sum               :", np.sum(a))

q(18, "Normal, Binomial and Poisson distributions")
"""
NORMAL   np.random.normal(loc, scale, size)
         Continuous, bell-shaped, symmetric around the mean.
         Used for: heights, marks, measurement errors.

BINOMIAL np.random.binomial(n, p, size)
         Discrete; number of successes in n independent yes/no trials with
         success probability p.
         Used for: coin flips, number of defective items in a batch.

POISSON  np.random.poisson(lam, size)
         Discrete; number of events in a fixed interval when events occur
         independently at an average rate lam.
         Used for: website hits per minute, calls per hour.

COMPARISON
 Normal   -> continuous values, parameters: mean, standard deviation.
 Binomial -> counts out of a FIXED number of trials n, parameters: n, p.
 Poisson  -> counts with NO fixed upper limit, parameter: rate lambda.
"""
print("Normal  (mean 50, sd 10):", np.random.normal(50, 10, 5).round(2))
print("Binomial (n=10, p=0.5)  :", np.random.binomial(10, 0.5, 5))
print("Poisson (lambda=4)      :", np.random.poisson(4, 5))

q(19, "Text files vs binary .npy files")
"""
                       TEXT (.txt / .csv)            BINARY (.npy)
 Functions             np.savetxt / np.loadtxt       np.save / np.load
 Readable by humans    Yes                           No
 File size             Larger                        Smaller (compact)
 Speed                 Slower (parse text)           Much faster
 Precision             May lose precision (format)   Exact, dtype and shape kept
 Compatibility         Excel, other programs         Mainly NumPy / Python

JUDGEMENT: For a LARGE dataset the binary .npy format is better, because it
is faster to read/write, takes less disk space, and preserves the exact
data type, shape and precision. Use text/CSV only when the file must be
read by people or by other software.
"""
import os

big = np.random.rand(1000, 100)
np.savetxt("big.txt", big)
np.save("big.npy", big)
print("Text file size  :", os.path.getsize("big.txt"), "bytes")
print("Binary file size:", os.path.getsize("big.npy"), "bytes")

q(20, "4x4 random array -> reshape -> split -> mean of each part")
# Step 1: create a 4x4 array of random numbers (16 values)
arr = np.random.randint(1, 100, size=(4, 4))
print("Step 1 - 4x4 random array:\n", arr)

# Step 2: reshape to 2x8 (same 16 elements, new shape)
reshaped = arr.reshape(2, 8)
print("Step 2 - reshaped to (2, 8):\n", reshaped)

# Step 3: split into two equal parts (column-wise, each 2x4)
part1, part2 = np.split(reshaped, 2, axis=1)
print("Step 3 - part 1:\n", part1)
print("         part 2:\n", part2)

# Step 4: mean of each part
print("Step 4 - mean of part 1:", part1.mean())
print("         mean of part 2:", part2.mean())
"""
PURPOSE OF EACH STEP
1. Creation : generates sample data (np.random.randint).
2. Reshape  : changes the layout without changing data (16 = 2 x 8), so the
              data can be divided evenly.
3. Split    : divides the array into two equal sub-arrays for separate
              analysis (np.split).
4. Mean     : summarizes each part with one number so the parts can be compared.
"""

print("\nAll programs executed successfully.")
