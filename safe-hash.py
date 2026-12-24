#!/usr/bin/env python3

import hashlib
import secrets

PWD_LGT = 11
NO_PASS = 10
DIGITS = "0123456789"


def generate_random_number_string():
    return "".join(secrets.choice(DIGITS) for _ in range(PWD_LGT))


def md5_hash(text):
    return hashlib.md5(text.encode()).hexdigest()


def main():
    for _ in range(NO_PASS):
        password = generate_random_number_string()
        print(md5_hash(password))


if __name__ == "__main__":
    main()
