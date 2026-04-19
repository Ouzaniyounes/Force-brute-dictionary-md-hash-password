import hashlib
import string
import itertools
import time

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()


def main():
    alphabet = string.ascii_lowercase

   
    passwords = ["lona", "brut", "hach", "code"]

   
    hashes = []
    for p in passwords:
        hashes.append(md5(p))

    print("Hashes:", hashes)
    print()

   
    print("Brute force...")

    start = time.time()
    found = {}

    for p in itertools.product(alphabet, repeat=4):
        word = "".join(p)

        h = md5(word)

        if h in hashes:
            print("found:", word, "->", h)
            found[h] = word

        if len(found) == len(hashes):
            break

    end = time.time()
    print("time brute:", end - start)
    print()

   
    print("Dictionary attack...")

    start = time.time()
    found2 = {}

    for p in itertools.product(alphabet, repeat=4):
        word = "".join(p)

   
        ok = True
        for i in range(len(word) - 1):
            if word[i] == word[i+1]:
                ok = False
                break

        if ok:
            h = md5(word)

            if h in hashes:
                print("found:", word, "->", h)
                found2[h] = word

        if len(found2) == len(hashes):
            break

    end = time.time()
    print("time dictionary:", end - start)


main()