from random import randint

def quicksort(T : list[int]) -> list[int] :

    if is_sorted(T) : return T
    
    i = partition(T,0,len(T)-1)

    return quicksort(T[:i])+[T[i]]+quicksort(T[i+1:])

def partition(T, p, q):
    #print(f"Avant partition : {T[p:q+1]}")
    ind_pivot, pivot = get_pivot(T, p, q)
    #print(f"Pivot : {pivot} : {ind_pivot}")

    T[q], T[ind_pivot] = T[ind_pivot], T[q]

    i = p
    j = p

    while j < q:
        if T[j] < pivot:
            T[i], T[j] = T[j], T[i]
            i += 1
            j += 1
        else :
            j += 1

    T[i], T[q] = T[q], T[i]

    #print(f"Après partition : {T[p:q+1]}")
    return i

def get_pivot(T, p,q) :
    r = (p+q)//2
    if T[p]<=T[r]<=T[q] or T[q]<=T[r]<=T[p]: return (r,T[r])
    elif T[r]<=T[p]<=T[q] or T[q]<=T[p]<=T[r] : return (p,T[p])
    else : return (q,T[q])

def is_sorted(T) :
    sorted_T = True
    for i in range(len(T)-1) :
        if T[i+1]<T[i] : 
            sorted_T = False
    return sorted_T

if __name__ =='__main__' :
    for i in range(1000) :
        T = [randint(0,1_000_000) for _ in range(1000)]
        try :
            assert quicksort(T)==sorted(T)
            print("\033[32mTest passed successfully\033[0m")
        except :
            print(f"\033[31mErreur pour : {T}\033[0m")