

length_blue([], 0).
length_blue([_/Value | T], Count) :-
    Value = blue,
    length_blue(T, TailCount),
    Count is TailCount + 1.
length_blue([_/Value | T], Count) :-
    Value \== blue,
    length_blue(T, Count).

    
    