problem = Problem(initial_state=initial_state,environment=speed_person)

strategy = UniformCost()

search = TreeSearch(problem=problem, strategy=strategy)

result, path = search.run()
print(result)
print(path)