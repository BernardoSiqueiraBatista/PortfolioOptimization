
from pulp import *

max_Portfolio = LpProblem("MaxPortfolio", LpMaximize)

number = 4

x = LpVariable.dicts("x",range(number), lowBound=0)

stocks = ["INTB3","AZEV4","PETR4","BIDI11"]

returns = [0.02, 0.01, 0.5, 1.1]

prices = [100,200,150,100]

max_Portfolio += lpSum(x[i]*returns[i] for i in range(number))

budget = int(input("Tell me your budget: "))

max_Portfolio += lpSum(x[i]*prices[i] for i in range(number)) <= budget

status = max_Portfolio.solve()
for i in range(number):
    print(f"X{i} : ", value(x[i]))


