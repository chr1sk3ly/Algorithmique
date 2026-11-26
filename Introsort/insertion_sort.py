def insertion_sort(T : list[int]) -> list[int] :
    for i in range(len(T)) :
        # Insérer e = T[i]
        j = i-1
        while j>=0 and T[j]>T[j+1] :
            T[j],T[j+1]=T[j+1],T[j]
            j-=1
    return T

if __name__ == '__main__' :
    assert insertion_sort([1,2,9,8,5]) == [1,2,5,8,9]