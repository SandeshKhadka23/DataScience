"""
Caesar Cipher - Sender/Receiver communication demo
Roll No: 231335
"""


def encode(ch):
    """(i) encode: character -> number 0..25 (None if not a letter)."""
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        return ord(ch) - base
    return None


def decode(num, is_upper):
    """(ii) decode: number 0..25 -> character."""
    base = ord('A') if is_upper else ord('a')
    return chr(num + base)


def caesare(k, ch):
    """Encrypt ONE character: encode, then shift forward by k."""
    n = encode(ch)
    if n is None:                      # spaces, digits, punctuation unchanged
        return ch
    shifted = (n + k) % 26             # shift
    return decode(shifted, ch.isupper())


def caesard(k, ch):
    """Decrypt ONE character: reverse shift by k, then decode."""
    n = encode(ch)
    if n is None:
        return ch
    shifted = (n - k) % 26             # reverse shift
    return decode(shifted, ch.isupper())


def main():
    # ---- Shared secret key: last two digits of roll no (231335) mod 26 ----
    roll_no = "231335"
    k = int(roll_no[-2:]) % 26         # 35 mod 26 = 9

    # ---- Plaintext message x: full name (replace with your full name) ----
    x = "Sandesh"

    # ================= SENDER SIDE =================
    n = len(x)
    y_chars = []
    for i in range(n):                 # parse x into individual characters
        y_chars.append(caesare(k, x[i]))
    y = "".join(y_chars)               # concatenate y1 ... yn

    print("=== SENDER ===")
    print("Plaintext  x :", x)
    print("Key        k :", k)
    print("Ciphertext y :", y)
    print("Sending (y, k) to receiver ...\n")

    # ================ RECEIVER SIDE ================
    n = len(y)
    x_chars = []
    for i in range(n):                 # parse y into individual characters
        x_chars.append(caesard(k, y[i]))
    x_recovered = "".join(x_chars)     # concatenate x1 ... xn

    print("=== RECEIVER ===")
    print("Received   y :", y)
    print("Received   k :", k)
    print("Plaintext  x :", x_recovered)
    print("Match        :", x == x_recovered)


if __name__ == "__main__":
    main()