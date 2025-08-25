#Learning Pulp...

from pulp import *

x = LpVariable("x", lowBound=0)

y = LpVariable("y",lowBound=0)


prob = LpProblem("myProblem", LpMaximize)

prob += 2*x + y <= 5

prob += x+y

status = prob.solve()

print(value(x))
print(value(y))
print(LpStatus[status])

#Now I am going to create a problem witch includes a list of variables, like X1,X2,X3..

n=3 

prob = LpProblem("Nome", LpMaximize)

x=LpVariable.dicts('x',range(3),lowBound=0)

prob += lpSum([x[i] for i in range(n)])

coef = [1,2,3]
prob += lpSum(coef[i]*x[i] for i in range(n)) <= 10

status = prob.solve()

print(LpStatus[status])

for i in range(n):
    print(f"x[{i}] =", x[i].varValue)
print("Objective =", value(prob.objective))

      










