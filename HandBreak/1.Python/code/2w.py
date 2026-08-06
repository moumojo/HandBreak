# fruits = ["苹果", "香蕉", "橙子"]
# print(fruits[2])


# age = int(input("你几岁？"))
# if age >= 18:
#     print("你成年了")

# # 模板：把列表里的数全部加起来
# numbers = [10, 20, 30, 40, 50]
# total = 0
# for n in numbers:
#     total = total + n
# print(f"和是 {total}")
# print(f"平均是 {total/len(numbers)}")

# 模板：遍历字典并判断
# scores = {"小明": 92, "小红": 45, "小刚": 78}
# scores["小杨"] = 60
# for name in scores:
#     if scores[name] >= 60:
#         print(f"{name} 及格")

s = "我 喜欢 苹果 我 喜欢 梨"
s = s.split(" ")
print(s)
count = {}

for i in s:
    if i in count:
        count[i] = count[i] + 1
    else:
        count[i] = 1
print(count)
