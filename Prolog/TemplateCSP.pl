template([var1/_,var2/_,var3/_]).

domains(var1,[1,2,3]).
domains(var2,[3,4,5,6]).
domains(var3,[3,7,8,9]).

search([]).
search([H|Others]):-
    search(Others),
    H = Var/Value,
    domains(Var,Domains),
    member2(Value,Domains),
   	%all_equals([Var/Value|Others]).
    fixed_constraint(Var/Value),
    same_value(var1/Value,var2,Others),
    sum_constraint([Var/Value|Others], 14).
    


same_value(_/Value,Var2,State):-
    var_in_state(Var2,State,Value2),
    !,
    Value == Value2.
same_value(_/_,_,_).
    
var_in_state(Var,[Var/Value|_], Value):- !.
var_in_state(Var,[_|T],Value):-
    var_in_state(Var,T,Value).

member2(X,[X|_]).
member2(X,[_|T]):-
    member2(X,T).

all_equals([_]):- !.
all_equals([H|[H1|T]]):-
    H = _/Value,
    H1 = _/Value1,
    Value == Value1, !,
    all_equals([H|T]).

fixed_constraint(var1/Value):-
    !,
    fixed_value(var1/Value, 3).
fixed_constraint(_/_).

fixed_value(_/Value,FixedValue):-
    Value == FixedValue.


%controllare se tutte le variabili sono assegnate.
state_lenght([],0).
state_lenght([_|T], Lenght):-
    state_lenght(T,TailLenght),
    Lenght is TailLenght+1.

values_sum([_/Value],Value).
values_sum([_/Value |T], Sum):-
    values_sum(T, TailSum),
    
    Sum is Value + TailSum.

sum_constraint(State, Limit):-
    state_lenght(State,3),
    !,
    values_sum(State,Sum),
    Sum > Limit.
sum_constraint(_,_).

    
    

