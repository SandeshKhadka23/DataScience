"""
Caesar Cipher - Brute Force Attack (Breaker side)
Known to breaker: algorithm (open) + intercepted ciphertext C
Goal: recover plaintext P (p_i = c_i - k) and the key K
"""


def encode(ch):
    """Letter -> number 0..25 (None if not a letter)."""
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        return ord(ch) - base
    return None


def decode(num, is_upper):
    """Number 0..25 -> letter."""
    base = ord('A') if is_upper else ord('a')
    return chr(num + base)


def caesard(k, ch):
    """Reverse shift one character by k (p = c - k mod 26)."""
    n = encode(ch)
    if n is None:                      # spaces/punctuation unchanged
        return ch
    return decode((n - k) % 26, ch.isupper())


def main():
    C = "PHHW PH DIWHU WKH WRJD SDUWB"     # intercepted ciphertext
    L = len(C)

    print("Ciphertext C:", C)
    print("-" * 45)

    for K in range(1, 26):                  # outer loop: all possible keys
        chars = []
        for i in range(L):                  # inner loop: every character
            chars.append(caesard(K, C[i]))
        P = "".join(chars)
        print(f"K = {K:2d} : {P}")          # print after each K

    print("-" * 45)
    print("Observe the output: the line that reads as meaningful English")
    print("gives the key K and the plaintext P.")


if __name__ == "__main__":
    main()