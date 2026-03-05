minList([],[]).
minList([L|Ls],[M|Ms]):-
    min_list(L,M),
    minList(Ls,Ms).






min_list([X],X).
min_list([H|T],M):-
    min_list(T,M1),
    ( H =< M1 -> M=H ; M = M1 ).

