from math import floor
from random import randint
from time import time
from bubble_sort import bubble_sort

def tri_dobosiewicz(T):
    n = len(T)
    intv = n
    fini = False

    while intv > 1 or not fini:
        intv = floor(intv / 1.3)
        if intv < 1:
            intv = 1

        i = 0
        fini = True

        while i + intv < n:
            if T[i] > T[i + intv]:
                T[i], T[i + intv] = T[i + intv], T[i]
                fini = False
            i += 1

    return T


if __name__ == '__main__' :
    for i in range(100) :
        T = [randint(0,1_000_000) for _ in range(100)]
        try :
            assert tri_dobosiewicz(T)==sorted(T)
            print("\033[32mTest passed successfully\033[0m")
        except :
            print(f"\033[31mErreur pour : {T}\033[0m")

    # Vérification des performances

    # Pour Bubble
    a = time()
    for _ in range(50) :
        T = [randint(0,1_000_000) for _ in range(1000)]
        bubble_sort(T)
    b = time()

    print(f"Bubble sort : {b-a}")


    # Pour dobosiewicz
    a = time()
    for _ in range(50) :
        T = [randint(0,1_000_000) for _ in range(1000)]
        tri_dobosiewicz(T)
    b = time()

    print(f"Tri Dobosiewicz : {b-a}")
