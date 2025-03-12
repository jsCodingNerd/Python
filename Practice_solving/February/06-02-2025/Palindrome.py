def fun1(str):
  upper = 0
  lower = 0
  for i in str:
    if i.isupper():
      upper+=1
    elif i.islower():
      lower+=1
  print(f"The number of uppercase letters is {upper} and the number of lowercase letters is {lower}.")

fun1("SaaaJKJHH")