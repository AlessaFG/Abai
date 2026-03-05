pari_dispari(0,pari).
pari_dispari(1,dispari).
pari_dispari(N,Risulato):-
    N1 is N-2,
    pari_dispari(N1,Risulato).
    