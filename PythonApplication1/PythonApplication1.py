
# Step 1: Choose two prime numbers

from sympy import randprime
from sympy import mod_inverse
import math

# nejaušs pirmskaitlis intervālā


p = randprime(10**100, 10**101)
q = randprime(10**100, 10**101)
print()
print("p:", p,"\nq: " , q)


# Step 2: Compute n and phi(n)
n = p * q
phi = (p - 1) * (q - 1)
print("n: ", n, "\nphi:", phi)


# Step 3: Choose public exponent e
e = 65537  # typical choice for e
while math.gcd(e, phi) != 1 :
    e = randprime(3, phi)
print("e: ", e, " is coprime to phi, suitable for use.")


# Step 4: Compute private exponent d
# d is modular inverse of e mod phi
# def mod_inverse(e, phi):
#     for d in range(1, phi):
#         if (d * e) % phi == 1:
#             return d

d = mod_inverse(e, phi)

print("Public key (e, n):", (e, n))
print("Private key (d, n):", (d, n))

message = 0
while message ==0:
    m = input("Enter a message (as an integer less than n) to encrypt: ")
    a = int(m)
    if a < n:
        message = a
    else:
        print("Message must be less than n. Please try again.")

#message = 65  # must be < n
# --- Encryption ---
def rsa_encrypt(m, e, n):
            return pow(m, e, n)

cipher = rsa_encrypt(message, e, n)

print("\nOriginal message:", message)
print("Encrypted:", cipher)


# --- Decryption ---

def rsa_decrypt(c, d, n):
            return pow(c, d, n)

decrypted = rsa_decrypt(cipher, d, n)

print("Decrypted:", decrypted)