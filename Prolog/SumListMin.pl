
sumList([],[]).
sumList([L|Ls],[M|Ms]):-
    sum_list(L,M),
    sumList(Ls,Ms).
    
    
minSumList(TutteListe,X):-
    sumList(TutteListe,SumList),
    min_list(SumList,X),!.





sum_list([X],X).
sum_list([H|T],Sum):-
    sum_list(T,SumTail),
    Sum is SumTail + H.

min_list([X],X).
min_list([H|T],M):-
    min_list(T,M1),
    ( H < M1, H=M; M1=M).