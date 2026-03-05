

member2(X,[X|_]).
member2(X,[_|T]):-
    member2(X,T).

split([],_,[],[]).
split([H|T],B,[H|C],D):-
    member2(H,B),
    split(T,B,C,D).

split([H|T],B,C,[H|D]):-
    not(member2(H,B)),
    split(T,B,C,D).
