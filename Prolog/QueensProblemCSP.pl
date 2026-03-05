template([1/Y1,2/Y2,3/Y3, 4/Y4]).



solution([]).
solution([H|Others]):-
    solution(Others),
    H = Q/Y,
    member2(Y,[1,2,3,4]),
    noattack(Q/Y,Others).



member2(X,[X|_]).
member2(X,[_|T]):-
    member2(X,T).



different_rows(_/_, []).
different_rows(_/Y,[_/Y1|Others]):-
    Y =\= Y1,
    different_rows(_/Y,Others).

noattack(_/_,[]).
noattack(Q/Y,[Q1/Y1|Others]):-
    Y =\= Y1,
    Y1 - Y =\= Q1 - Q,
    Y1 - Y =\= Q - Q1,
    noattack(Q/Y,Others).
    

    


