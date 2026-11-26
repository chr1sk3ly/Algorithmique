from quick_sort import *
from heapsort import *
from insertion_sort import *
from math import log2
K = 2
S = 16

def introsort(T : list[int], max_depth : int | None = None) -> list[int] :

    if max_depth == None :
        max_depth = K*log2(len(T))

    if max_depth <= 0 :
        print("\033[93mBasculement en Heapsort\033[0m")
        return heapsort(T)

    if len(T) <= S :
        #print("Tableau petit : tri par insertion")
        return insertion_sort(T)
    
    i = partition(T,0,len(T)-1)

    return introsort(T[:i],max_depth-1)+[T[i]]+introsort(T[i+1:],max_depth-1)
"""
if __name__ =='__main__' :
    for i in range(100) :
        T = [randint(0,1_000_000) for _ in range(1000)]
        try :
            assert introsort(T)==sorted(T)
            #print("\033[32mTest passed successfully\033[0m")
        except :
            print(f"\033[31mErreur pour : {T}\033[0m")
"""
N = 100

tests = {
    "Croissant": list(range(N)),
    "Décroissant": list(range(N, 0, -1)),
    "Identique": [42] * N,
    "Deux valeurs": [i % 2 for i in range(N)],
    "Montagne": list(range(N//2)) + list(range(N//2, 0, -1)),
    "Vallée": list(range(N//2, 0, -1)) + list(range(N//2)),
    "Presque identique": [1] * (N-1) + [2],
}

for name, T in tests.items():
    try : 
        assert introsort(T.copy()) == sorted(T)
        print("\033[32mTest passed successfully\033[0m")
    except :
        print(f"\033[31mErreur pour : {T}\033[0m")