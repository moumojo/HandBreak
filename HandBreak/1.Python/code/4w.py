# context = input()
# context = context.split()

# sum = 0

# for i in range(len(context)):
#     context[i] = int(context[i])
#     sum += context[i]

# average = sum/len(context)
# print(f"{average:.2f}")
# print(f"{sum:.2f}")

# context = "猫 吃 鱼 狗 吃 骨头 猫 喜欢 鱼"
# context = context.split()

# count = {}

# for i in context:
#     if i in count:
#         count[i] += 1
#     else:
#         count[i] = 1
# print(count)

# year = int(input())

# print(year)

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("yes")
# else:
#     print("no")

# def c_to_f(c):
#     return c * 9 / 5 + 32

# def f_to_c(h):
#     return (h - 32) * 5 / 9 

# num = input("shuzi")

# if num == "1":
#     print(f"{c_to_f(int(input('C:'))):.2f}")
# elif num == "2":
#     print(f"{f_to_c(int(input('F:'))):.2f}")

with open("成绩.csv", "w", encoding="utf-8") as f:
    f.write("姓名,语文,数学\n小明,88,92\n小红,75,80\n小刚,60,55")

with open("成绩.csv", "r", encoding="utf-8") as f:
   context = f.read()

print(context)

context = context.split()
print(context)

mes_sum = {}

for i in range(len(context)):
    context[i] = context[i].split()
    context[i] = context[i][0].split(",")


for i in range(1, len(context), 1):
    mes_sum[context[i][0]] = int(context[i][1]) + int(context[i][2])
print("1")
print(mes_sum)

sum = 0

for i in range(len(mes_sum)):
    sum += mes_sum[context[i+1][0]]
print(sum/(len(mes_sum)))
