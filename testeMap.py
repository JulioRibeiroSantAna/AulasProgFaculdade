def aplicar_formula_baskara(a: int, b: int, c: int):
    return ((-b + (b**2 - 4*a*c)**(1/2)) / (2*a), (-b - (b**2 - 4*a*c)**(1/2)) / (2*a))

a, b, c = map(int, input().split())
result = aplicar_formula_baskara(a, b, c)