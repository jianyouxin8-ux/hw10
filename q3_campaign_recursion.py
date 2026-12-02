def cumulative_spend(daily_spend, n):
    if n <= 0:
        return 0
    prev_total = cumulative_spend(daily_spend, n - 1)
    return prev_total + daily_spend[n - 1]


def main():
    student_id = input("請輸入完整學號：").strip().upper()
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])
    s = a + b + c

    daily_spend = [
        100 + 10 * a,
        150 + 10 * b,
        0,
        200 + 10 * c,
        50 + 10 * s,
    ]
    target_days = 3 + c % 3

    print(f"學號：{student_id}")
    print(f"每日費用：{daily_spend}")
    print(f"指定n：{target_days}")
    print(f"指定前{target_days}天累計：{cumulative_spend(daily_spend, target_days)}元")

    for days in range(0, 6):
        print(f"前{days}天：{cumulative_spend(daily_spend, days)}元")

    print(f"空資料：{cumulative_spend([], 0)}元")


if __name__ == "__main__":
    main()
