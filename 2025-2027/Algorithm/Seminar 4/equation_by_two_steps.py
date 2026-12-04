'''
    Solving an equation (Y = 3 * X + 5) in 2 steps
'''
def calc_equation(x):
    t = 3 * x
    y = t + 5
    return y

x = int(input('Input x: '))
y = calc_equation(x)
print('Output:', y)