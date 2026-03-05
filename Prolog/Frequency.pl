count([], _ , 0).
count([H|T],Parola, Result):-
    H == Parola,
    count(T,Parola,TailLenght),
    Result is TailLenght +1.

count([H|T],Parola, Result):-
    H \== Parola,
    count(T,Parola,Result).

lenght([],0).
lenght([_|T],Result):-
    lenght(T,TailLenght),
    Result is TailLenght + 1.

frequency([],0,_).
frequency(List, Frequenza, Parola):-
    count(List,Parola,NumeroOcc),
    lenght(List,Lenght),
    Lenght > 10,!,
    Lenght < 100,!,
    Frequenza is NumeroOcc/Lenght.

frequency(List, Frequenza, Parola):-
    count(List,Parola,NumeroOcc),
    lenght(List,Lenght),
    Frequenza is 0.1.