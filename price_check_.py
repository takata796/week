price=int(input("価格を入力してください:"))
try:
    if price<0:
        print("0以上を入力してください。")
    else:
        if price>=10000:
           print("高額商品です。")
        total=price*1.1
        print(f"税込価格は{total:.2f}円です。")
except ValueError:
        print("数字を入力してください！")