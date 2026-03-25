from decimal import *

def bbp_algorithm(digits):
    getcontext().prec = digits + 1
    pi = Decimal(0)
    for k in range(digits):
        pi += Decimal(1) / 16 ** k * (
              Decimal(4) / (8 * k + 1)
            - Decimal(2) / (8 * k + 4)
            - Decimal(1) / (8 * k + 5)
            - Decimal(1) / (8 * k + 6)
        )
    return pi

digits  = int(input("input number : "))
approx_pi = bbp_algorithm(digits)

pi_str = str(approx_pi)
if '.' in pi_str:
    integer_part, decimal_part = pi_str.split('.')
    digit = 10
    grouped_decimal = ' '.join([decimal_part[i:i+digit] for i in range(0, len(decimal_part), digit)])
    print(f"計算された円周率: {integer_part}.{grouped_decimal}")
else:
    print(f"計算された円周率: {pi_str}")
