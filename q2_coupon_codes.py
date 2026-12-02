def collect_codes(raw_codes, saved=None):
    merged_codes = []
    if saved is not None:
        merged_codes.extend(saved)

    for raw_entry in raw_codes:
        normalized = raw_entry.strip().upper()
        if normalized != "" and normalized not in merged_codes:
            merged_codes.append(normalized)

    return merged_codes


def main():
    student_id = input("請輸入完整學號：").strip().upper()
    tail = student_id[-3:]

    saved = ["BASE"]
    raw_a = [" welcome" + tail + " ", "vip" + tail, "",
             "WELCOME" + tail, "   "]
    raw_b = [" new" + tail + " ", " welcome" + tail + " "]

    result_a = collect_codes(raw_a, saved=saved)
    result_b = collect_codes(raw_b)

    print(f"學號：{student_id}")
    print(f"活動A：{result_a}")
    print(f"活動B：{result_b}")
    print(f"原始saved：{saved}")
    print(f"原始raw_a：{raw_a}")
    print(f"空資料：{collect_codes([])}")


if __name__ == "__main__":
    main()
