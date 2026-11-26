from tas import Tas

def heapsort(T : list[int]) -> list[int] :
    # Etape 1 : création du tas
    T_tas = Tas([])
    for e in T :
        T_tas.ajout_au_tas(e)

    #T_tas.print()

    # Etape 2 : ceuillette de racine + remonter

    T_sorted = []
    while T_tas.tas :
        T_sorted.append(T_tas.cueillir_racine())
        #print("#"*len(T_tas.tas))
        #T_tas.print()

    return T_sorted

if __name__ == '__main__' :
    T = [5,8,4,1,9,2,3]
    assert heapsort(T) == [1,2,3,4,5,8,9]