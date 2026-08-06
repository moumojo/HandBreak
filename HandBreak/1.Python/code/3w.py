# def subtract(a, b):
#     return a - b          # 这里应该改

# print(subtract(10, 3))    # 期望输出 7

# with open("笔记.txt", "w", encoding="utf-8") as f:
#     f.write("diyihang\n")
#     f.write("dierhang\n")

# with open("笔记.txt", "r", encoding="utf-8") as f:
#     content = f.read()
# print(content)


# def f_c(f):
#     return (f - 32) * 5 / 9

# print(f"100 华氏度 = {f_c(100):.2f} 摄氏度")

# def avg3(a, b, c):
#     return (a + b + c) / 3

# print(avg3(70, 80, 90)) 

with open("data.txt", "w", encoding="utf-8") as f:
    n = [12, 8, 21, 15, 30]
    for i in range(len(n)):
        f.write(str(n[i])+"\n")

with open("data.txt", "r", encoding="utf-8") as f:
    context = f.read()
print(context)

context = context.split()
print(context)

max = 0

for i in range(len(context)):
    context[i] = int(context[i])
    if context[i] > max:
        max = context[i]
    
print(max)


