def select_clicks(raw_clicks, min_clicks=10):
    trimmed_stream = map(lambda token: token.strip(), raw_clicks)
    filtered_stream = filter(None, trimmed_stream)
    cleaned_numbers = list(map(int, filtered_stream))
    passed_clicks = list(filter(lambda val: val >= min_clicks, cleaned_numbers))
    return (cleaned_numbers, passed_clicks)


def print_ranking(click_list):
    descending_clicks = sorted(click_list, reverse=True)
    for position, click_count in enumerate(descending_clicks, start=1):
        print(f"第{position}名：{click_count}次")


def main():
    student_id = input("請輸入完整學號：").strip().upper()
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])

    raw_clicks = [
        str(10 + a),
        "0",
        "",
        " " + str(5 + b) + " ",
        "   ",
        str(15 + c),
        str(5 + b),
    ]
    min_clicks = 5 + b

    cleaned_numbers, passed_clicks = select_clicks(raw_clicks, min_clicks=min_clicks)

    print(f"學號：{student_id}")
    print(f"點擊門檻：{min_clicks}")
    print(f"清理結果：{cleaned_numbers}")
    print(f"合格結果：{passed_clicks}")
    print(f"合格筆數：{len(passed_clicks)}")
    print(f"合格合計：{sum(passed_clicks)}")

    print_ranking(passed_clicks)

    _, high_threshold_clicks = select_clicks(raw_clicks, min_clicks=100)
    print(f"門檻100合格結果：{high_threshold_clicks}")
    print(f"門檻100合格筆數：{len(high_threshold_clicks)}")
    print(f"門檻100合格合計：{sum(high_threshold_clicks)}")
    if len(high_threshold_clicks) == 0:
        print("無符合門檻的素材")


if __name__ == "__main__":
    main()
