# Rabbits and Recurrence Relations

## OVERVIEW
This program computes the total number of rabbit pairs after `n` months, given that each mature pair produces `k` new pairs every month.
It is a solution to the **"Rabbits and Recurrence Relations"** Rosalind problem **(ID: FIB)**. The tool is simple, efficient, and ideal for practicing recurrence relations and file handling in Python.

---

## FEATURES
- Reads `n` (number of months) and `k` (litter size, pairs produced per mature pair) from a file (`rosalind_fib.txt`)
- Computes the total rabbit population using the recurrence relation `F(n) = F(n-1) + k * F(n-2)`
- Clean, well-commented code with proper functions and type hints

---

## ⚠️ IMPORTANT NOTE
> <u>**!!!Please put the input file with name rosalind_fib.txt in the same folder as the code, otherwise you will receive an Error File Not Found!!!**</u>

---

## EXAMPLE
**Input** (rosalind_fib.txt):
```
5 3
```
**Output:**
```
19
```

---

## HOW IT WORKS
1. The program reads `n` and `k` from the input file
2. It applies the recurrence relation `F(i) = F(i-1) + k * F(i-2)`, starting from `F(1) = F(2) = 1`
3. It iterates up to month `n`, updating the pair counts at each step
4. Finally, it prints the total number of rabbit pairs after `n` months

**Worked example** (n=5, k=3):
```
F(1) = 1
F(2) = 1
F(3) = F(2) + 3*F(1) = 4
F(4) = F(3) + 3*F(2) = 7
F(5) = F(4) + 3*F(3) = 19
```

---

## TECHNOLOGIES USED
- **Python**
- **TXT File**
