from pulp import *

prob = LpProblem("Logistics_Optimization", LpMinimize)

a_m1 = LpVariable('a_m1', lowBound = 0)
a_m2 = LpVariable('a_m2', lowBound = 0)
a_m3 = LpVariable('a_m3', lowBound = 0)
a_m4 = LpVariable('a_m4', lowBound = 0)
a_m5 = LpVariable("a_m5", lowBound = 0)
b_m1 = LpVariable('b_m1', lowBound = 0)
b_m2 = LpVariable('b_m2', lowBound = 0)
b_m3 = LpVariable('b_m3', lowBound = 0)
b_m4 = LpVariable('b_m4', lowBound = 0)
b_m5 = LpVariable("b_m5", lowBound = 0)
c_m1 = LpVariable('c_m1', lowBound = 0)
c_m2 = LpVariable('c_m2', lowBound = 0)
c_m3 = LpVariable('c_m3', lowBound = 0)
c_m4 = LpVariable('c_m4', lowBound = 0)
c_m5 = LpVariable("c_m5", lowBound = 0)




prob += 2*a_m1 + 3*a_m2 + a_m3 + 4*a_m4 + 5*a_m5 + 3*b_m1 + 2*b_m2 + 4*b_m3 + b_m4 + 3*b_m5 + 4*c_m1 + c_m2 + 3*c_m3 + 2*c_m4 + 2*c_m5


prob += a_m1 + a_m2 + a_m3 + a_m4 + a_m5 <= 100
prob += b_m1 + b_m2 + b_m3 + b_m4 + b_m5 <= 150 
prob += c_m1 + c_m2 + c_m3 + c_m4 + c_m5 <= 80 

prob += a_m1 + b_m1 + c_m1 == 60
prob += a_m2 + b_m2 + c_m2 == 80
prob += a_m3 + b_m3 + c_m3 == 50
prob += a_m4 + b_m4 + c_m4 == 70
prob += a_m5 + b_m5 + c_m5 == 40

prob += a_m1+a_m2+a_m3+a_m4+a_m5 + b_m1+b_m2+b_m3+b_m4+b_m5 + c_m1+c_m2+c_m3+c_m4+c_m5 <= 310


prob.solve()


print(f"Склад А → магазины: {value(a_m1)}, {value(a_m2)}, {value(a_m3)}, {value(a_m4)}, {value(a_m5)}")
print(f"Склад B → магазины: {value(b_m1)}, {value(b_m2)}, {value(b_m3)}, {value(b_m4)}, {value(b_m5)}")
print(f"Склад C → магазины: {value(c_m1)}, {value(c_m2)}, {value(c_m3)}, {value(c_m4)}, {value(c_m5)}") 
print(f"Минимальная стоимость: {value(prob.objective)}")