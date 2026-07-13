def read_info_from_txt(file_path: str) -> tuple[int, int]: # Reads file in sequence n(number of months), and k(number of pairs)
    with open(file_path) as f: # Open the file for reading
        n, k = map(int, f.read().split())
    return n, k

def count_rabbits(n: int, k: int) -> int:
    prev2, prev1 = 1, 1  # F(1) и F(2)
    for i in range(3, n + 1):
        current = prev1 + k * prev2  # F(i) = F(i-1) + k*F(i-2)
        prev2, prev1 = prev1, current
    return prev1

if __name__ == "__main__": # Entry point of code
    n, k = read_info_from_txt("rosalind_fib.txt")
    result = count_rabbits(n, k)
    print(result)


