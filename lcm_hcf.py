import sys
import math


def calculate_hcf_lcm(a, b):
    hcf = math.gcd(a, b)
    lcm = (a * b) // hcf
    return hcf, lcm


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python hcf_lcm.py <a> <b>")
        sys.exit(1)

    a = int(sys.argv[1])
    b = int(sys.argv[2])

    hcf, lcm = calculate_hcf_lcm(a, b)

    print("First number (a):", a)
    print("Second number (b):", b)
    print("HCF:", hcf)
    print("LCM:", lcm)
