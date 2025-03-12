import math
import time

seed = time.time()

random_float = 5+(seed*1000)%10
print(random_float)
print("random float between 5 and 50 is ",random_float)