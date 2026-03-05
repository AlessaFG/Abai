% environment

adj(wa, nt).
adj(sa, wa).
adj(nt, sa).
adj(nt, q).
adj(sa, q).
adj(q, nsw).
adj(sa, nsw).
adj(nsw, v).


template([wa/_, sa/_, nt/_, q/_, nsw/_, v/_, t/_]).

domains(_,[red,green, blue]).

csp(Result):-
    template(Result),
    search(Result).

search([]).
search([H|Others]):-
    search(Others),
    H = Var/Value,
    domains(Var,Domains),
    member(Value,Domains),
    color_constraint(Var/Value,Others),
    fixed_constraint(Var/Value),
    same_values(Var/Value,Var2,Others),
    diff_values(Var/Value,Var2,Others).
    
border(X,Y):-
    adj(X,Y),!.
border(X,Y):-
    adj(Y,X).


member(X,[X|_]).
member(X,[_|T]):-
    member(X,T).
color_constraint(Var/Value,[]).
color_constraint(Var/Value,[Var2/Value2|T]):-
    border(Var,Var2),
    !,
    Value \= Value2,
    color_constraint(Var/Value,T).
color_constraint(Var/Value,[H|T]):-
    color_constraint(Var/Value, T).

fixed_constraint(q/Value):-
    !,
    fixed_value(q/Value, red).

fixed_constraint(_/_).
    

fixed_value(_/Value, FixedValue):-
    Value == FixedValue.

var_in_state(Var,[Var/Value|_], Value):- !.
var_in_state(Var,[_|T],Value):-
    var_in_state(Var,T,Value).

same_values(sa/Value,v,State):-
    var_in_state(v,State,Value2),
    !,
    Value == Value2.
same_values(_/_,_,_).

%%
diff_values(wa/Value,t,State):-
    var_in_state(t,State,Value2),
    !,
    Value \== Value2.
diff_values(_/_,_,_).
    
    


