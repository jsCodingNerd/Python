
def calculate(a,b):
    sum = a+b
    div = a/b
    mul = a*b
    sub = a-b
    return sum,div,mul,sub
   

result_sum, result_div, result_mul, result_sub = calculate(100, 2)
print(f"Sum : {result_sum},\nDiv : {result_div},\nMul : {result_mul},\nSub : {result_sub}")