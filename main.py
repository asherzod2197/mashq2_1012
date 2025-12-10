# 1
kublar = [x ** 3 for x in range(1, 6)]
print(kublar)

# 2
roy = ["dog", "cat", "mouse"]
res = [x[0] for x in roy]
print(roy)
print(res)

# 3
roy = [-5, 3, -1, 0, 7, -2]
res = [x for x in roy  if x < 0]
print(roy)
print(res)

# 4
royxat = [f"{son} - juft" if son % 2 == 0 else f"{son} - toq" for son in range(1, 11)]
print(royxat)

# 5
import  math

roy = [4, 9, 16, 25]
res = [int(math.sqrt(x)) for x in roy]
print(roy)
print(res)
