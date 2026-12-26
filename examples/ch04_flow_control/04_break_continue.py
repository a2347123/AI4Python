"""第 4 章：break 与 continue 的用法。

运行：py examples/ch04_flow_control/04_break_continue.py
"""


def main() -> None:
    # ---------- 1. continue：跳过本次循环，进入下一次循环 ----------
    print("打印 1~10 之间的所有奇数：")
    for n in range(1, 11):
        if n % 2 == 0:  # 偶数就跳过
            continue
        print(n, end=" ")
    print()

    # continue 只跳过它所在的「那一层」循环
    for day in range(1, 4):
        print(f"---- 第 {day} 天 ----")
        for item in range(1, 4):
            if day == 2 and item == 2:
                continue  # 只跳过「第 2 天第 2 个」，外层循环照常继续
            print(f"第 {day} 天，第 {item} 项任务完成")
            print("  完成后的休息时间")

    # ---------- 2. break：立刻结束整个循环 ----------
    print("在 1~100 中找第一个能被 7 整除且个位是 5 的数：")
    for n in range(1, 101):
        if n % 7 == 0 and n % 10 == 5:
            print("找到了：", n)
            break  # 找到后立刻退出循环，后面的数字不再检查

    # ---------- 3. 综合小练习：密码最多输入 3 次 ----------
    password = "python123"
    attempts = ["123456", "python", "python123"]  # 模拟用户的三次输入
    for index, guess in enumerate(attempts, start=1):
        if guess == password:
            print(f"第 {index} 次输入正确，登录成功！")
            break
        remaining = len(attempts) - index
        if remaining > 0:
            print(f"第 {index} 次输入错误，还剩 {remaining} 次机会")
        else:
            print("3 次机会已用完，账号已锁定")
    else:
        # 注意：for ... else 中的 else 只在循环「没有被 break 结束」时执行
        print("循环正常结束，没有触发 break")


if __name__ == "__main__":
    main()
