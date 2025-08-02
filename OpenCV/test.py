# import time
# start = time.time()
# import cv2
# print(f"导入耗时: {time.time()-start:.2f}秒")
# print(cv2.__version__)


height_ht = list(map(int, input().split()))
height_zzl, money = map(int, input().split())
add_height = 0
num = 0

add_height += (money//648) * 10
height_zzl += 30
height_zzl += add_height

for height in height_ht:
    if height_zzl >= height:
        num += 1
print(num)
