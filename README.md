# DAA Coursework: Recurrence Relations and Master Theorem

**Course:** Design and Analysis of Algorithms  
**Topic:** Recurrence Relations and Master Theorem

## Objective

This coursework analyzes recursive algorithms by following the sequence:

**Recursive code → work per call → recursive calls → recurrence relation → solution → time complexity.**

The analysis uses:
- expansion (repeated substitution);
- recursion trees;
- the Master Theorem for dividing recurrences;
- a recursion-tree/expansion method for decreasing-by-a-constant recurrences.

---

# Task 1. Decreasing Functions

For Functions 1–3, the input decreases by one at every recursive call. The recursion stops when `n <= 0`. Therefore, the recursion depth is `n` (more precisely, `n + 1` calls including the base call).

## Function 1

```java
void fun(int n) {
    if (n > 0) {
        System.out.println(n);
        fun(n - 1);
    }
}
```

**Recurrence:** `T(n) = T(n - 1) + 1`, with `T(0) = Θ(1)`.

- `a = 1`: one recursive call.
- `b = 1`: the input decreases by one.
- `f(n) = Θ(1)`: one print operation and constant control work.

**Expansion:**

```text
T(n) = T(n - 1) + 1
     = T(n - 2) + 1 + 1
     = T(n - 3) + 1 + 1 + 1
     ...
     = T(0) + n
     = Θ(n)
```

There is one node at each level and constant work at each level. The tree has `n` non-base levels, so its total work is `Θ(n)`.

**Result: `Θ(n)`.**

## Function 2

```java
void fun(int n) {
    if (n > 0) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n - 1);
    }
}
```

**Recurrence:** `T(n) = T(n - 1) + n`, with `T(0) = Θ(1)`.

- `a = 1`: one recursive call.
- `b = 1`: the input decreases by one.
- `f(n) = Θ(n)`: the loop executes `n` times.

**Expansion:**

```text
T(n) = T(n - 1) + n
     = T(n - 2) + (n - 1) + n
     = T(n - 3) + (n - 2) + (n - 1) + n
     ...
     = T(0) + 1 + 2 + ... + n
     = Θ(n(n + 1) / 2)
     = Θ(n²)
```

The recursion tree is a chain. The work by level, from the root to the last non-base level, is `n, n-1, n-2, ..., 1`. The sum is triangular.

**Result: `Θ(n²)`.**

## Function 3

```java
void fun(int n) {
    if (n > 0) {
        for (int i = 1; i < n; i = i * 2) {
            System.out.println(n);
        }
        fun(n - 1);
    }
}
```

**Recurrence:** `T(n) = T(n - 1) + log n`, with `T(0) = Θ(1)`.

- `a = 1`: one recursive call.
- `b = 1`: the input decreases by one.
- `f(n) = Θ(log n)`: the loop variable doubles on every iteration.

**Expansion:**

```text
T(n) = T(n - 1) + log n
     = T(n - 2) + log(n - 1) + log n
     = ...
     = T(0) + Σ(k = 1 to n) log k
     = T(0) + log(n!)
```

By Stirling's approximation, `log(n!) = Θ(n log n)`. Thus:

**Result: `Θ(n log n)`.**

The recursion tree is a chain with work `log n, log(n-1), ..., log 1`. Its total is `Θ(n log n)`.

## Function 4

```java
void fun(int n) {
    if (n > 0) {
        System.out.println(n);
        fun(n - 1);
        fun(n - 1);
    }
}
```

**Recurrence:** `T(n) = 2T(n - 1) + 1`, with `T(0) = Θ(1)`.

- `a = 2`: two recursive calls.
- `b = 1`: each call decreases the input by one.
- `f(n) = Θ(1)`: one print operation per non-base call.

**Expansion:**

```text
T(n) = 2T(n - 1) + 1
     = 2[2T(n - 2) + 1] + 1
     = 4T(n - 2) + 2 + 1
     = 8T(n - 3) + 4 + 2 + 1
     = ...
     = 2ⁿT(0) + (2ⁿ - 1)
     = Θ(2ⁿ)
```

At level `i`, there are `2ⁱ` calls. The depth is `n`, and the total number of nodes is `1 + 2 + 4 + ... + 2ⁿ = Θ(2ⁿ)`.

**Result: `Θ(2ⁿ)`.**

## General method for decreasing recurrences

For a recurrence of the form:

`T(n) = aT(n - b) + f(n)`

where `a >= 1` and `b > 0` are constants, repeatedly expand:

`T(n) = a^k T(n - kb) + Σ(i = 0 to k-1) a^i f(n - ib)`.

The recursion stops when `n - kb` reaches a constant, so the depth is approximately `n / b`. The total cost is the sum of the work across all levels. This form is not the standard divide-and-conquer Master Theorem `T(n) = aT(n/b) + f(n)`; the expansion/recursion-tree sum is the appropriate direct method.

For the four functions:
- `a = 1`, `b = 1`, `f(n) = 1` → `Θ(n)`.
- `a = 1`, `b = 1`, `f(n) = n` → `Θ(n²)`.
- `a = 1`, `b = 1`, `f(n) = log n` → `Θ(n log n)`.
- `a = 2`, `b = 1`, `f(n) = 1` → `Θ(2ⁿ)`.

The manual expansions and recursion-tree sums give the same results.

---

# Task 2. Dividing Functions

For these functions, the input is divided by two at each recursive call. The recursion stops when `n <= 1`. The tree height is `Θ(log₂ n)`.

The standard Master Theorem applies to:

`T(n) = aT(n/b) + f(n)`.

Let `p = log_b(a)`:
- **Case 1:** If `f(n) = O(n^(p-ε))` for some `ε > 0`, then `T(n) = Θ(n^p)`.
- **Case 2:** If `f(n) = Θ(n^p log^k n)` for `k >= 0`, then `T(n) = Θ(n^p log^(k+1) n)`.
- **Case 3:** If `f(n) = Ω(n^(p+ε))` for some `ε > 0` and the regularity condition `a f(n/b) <= c f(n)` holds for some constant `c < 1`, then `T(n) = Θ(f(n))`.

## Function 1

```java
void fun(int n) {
    if (n > 1) {
        System.out.println(n);
        fun(n / 2);
    }
}
```

**Recurrence:** `T(n) = T(n/2) + 1`.

- `a = 1`, `b = 2`, `f(n) = Θ(1)`.
- `p = log₂(1) = 0`, so `n^p = 1`.
- `f(n) = Θ(n^p)`: Master Theorem **Case 2**, with `k = 0`.

**Recursion tree:**

| Level | Number of calls | Input size per call | Work at level |
|---:|---:|---:|---:|
| 0 | 1 | n | 1 |
| 1 | 1 | n/2 | 1 |
| 2 | 1 | n/4 | 1 |
| i | 1 | n/2ⁱ | 1 |
| log₂ n | 1 | about 1 | base case |

There is one call per level, and each non-base level performs constant work. There are `Θ(log n)` levels.

**Result: `Θ(log n)`.** The tree analysis and Case 2 agree.

## Function 2

```java
void fun(int n) {
    if (n > 1) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n / 2);
    }
}
```

**Recurrence:** `T(n) = T(n/2) + n`.

- `a = 1`, `b = 2`, `f(n) = Θ(n)`.
- `p = log₂(1) = 0`, so `n^p = 1`.
- `f(n) = Θ(n)` is polynomially larger than `n^p`.
- Regularity: `a f(n/2) = n/2 <= c n` for `c = 1/2 < 1`.
- Master Theorem **Case 3** applies.

**Recursion tree:**

| Level | Number of calls | Input size per call | Work at level |
|---:|---:|---:|---:|
| 0 | 1 | n | n |
| 1 | 1 | n/2 | n/2 |
| 2 | 1 | n/4 | n/4 |
| i | 1 | n/2ⁱ | n/2ⁱ |
| log₂ n | 1 | about 1 | constant |

Total work:

`n + n/2 + n/4 + ... + 1 < 2n`.

This is a geometric series, so the total is `Θ(n)`.

**Result: `Θ(n)`.** The tree analysis and Case 3 agree.

## Function 3

```java
void fun(int n) {
    if (n > 1) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n / 2);
        fun(n / 2);
    }
}
```

**Recurrence:** `T(n) = 2T(n/2) + n`.

- `a = 2`, `b = 2`, `f(n) = Θ(n)`.
- `p = log₂(2) = 1`, so `n^p = n`.
- `f(n) = Θ(n^p)`: Master Theorem **Case 2**, with `k = 0`.

**Recursion tree:**

| Level | Number of calls | Input size per call | Work at level |
|---:|---:|---:|---:|
| 0 | 1 | n | n |
| 1 | 2 | n/2 | 2 × n/2 = n |
| 2 | 4 | n/4 | 4 × n/4 = n |
| i | 2ⁱ | n/2ⁱ | 2ⁱ × n/2ⁱ = n |
| log₂ n | about n | about 1 | Θ(n) |

Every non-base level performs `Θ(n)` total work. There are `Θ(log n)` levels, so the total is `Θ(n log n)`.

**Result: `Θ(n log n)`.** The tree analysis and Case 2 agree.

---

# Comparison of all seven functions

| Task | Function | Recurrence | Time complexity |
|---|---|---|---|
| Decreasing | 1 | `T(n) = T(n-1) + 1` | `Θ(n)` |
| Decreasing | 2 | `T(n) = T(n-1) + n` | `Θ(n²)` |
| Decreasing | 3 | `T(n) = T(n-1) + log n` | `Θ(n log n)` |
| Decreasing | 4 | `T(n) = 2T(n-1) + 1` | `Θ(2ⁿ)` |
| Dividing | 1 | `T(n) = T(n/2) + 1` | `Θ(log n)` |
| Dividing | 2 | `T(n) = T(n/2) + n` | `Θ(n)` |
| Dividing | 3 | `T(n) = 2T(n/2) + n` | `Θ(n log n)` |

The most expensive function is Decreasing Function 4, with exponential time `Θ(2ⁿ)`. Among the dividing functions, Function 3 is the most expensive, with `Θ(n log n)`.

## Implementations

Python implementations and a small command-line demonstration are in `code/recurrences.py`. They follow the seven function definitions from the coursework. The code is intended to demonstrate the recursive structures; large inputs should not be used for exponential Function 4.

## References

1. Course handout: *Design and Analysis of Algorithms — Recurrence Relations and Master Theorem*, supplied coursework PDF.
2. Thomas H. Cormen et al., *Introduction to Algorithms*, section on recurrences and the Master Theorem.
3. OpenDSA, materials on recurrence relations and recursive algorithm analysis.
