from random import randint

def bubble_sort(T) :
    for i in range(len(T)) :
        for j in range(i,len(T)) :
            if T[i]>T[j] :
                T[i],T[j] = T[j],T[i]
    return T


if __name__ == '__main__' :
    for i in range(100) :
        T = [randint(0,1_000_000) for _ in range(100)]
        try :
            assert bubble_sort(T)==sorted(T)
            print("\033[32mTest passed successfully\033[0m")
        except :
            print(f"\033[31mErreur pour : {T}\033[0m")