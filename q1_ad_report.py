def ad_report(impressions, clicks, target=3.0):
    if impressions <= 0:
        return (None, False)
    ctr_value = (clicks / impressions) * 100
    is_qualified = ctr_value >= target
    return (ctr_value, is_qualified)


def render_ad_summary(student_id, campaign_list, threshold):
    print(f"學號：{student_id}")
    print(f"CTR門檻：{threshold:.2f}%")

    qualified_total = 0
    for campaign_name, imp, clk in campaign_list:
        ctr_val, passed = ad_report(imp, clk, target=threshold)
        if passed:
            qualified_total += 1
        ctr_display = "無曝光資料" if ctr_val is None else f"{ctr_val:.2f}%"
        print(f"{campaign_name}：曝光={imp}，點擊={clk}，CTR={ctr_display}，達標={passed}")

    print(f"達標廣告數：{qualified_total}")


def main():
    student_id = input("請輸入完整學號：").strip().upper()
    a = int(student_id[-3])
    b = int(student_id[-2])
    c = int(student_id[-1])

    campaign_list = [
        ("搜尋廣告", 1000 + 100 * a, 30 + 5 * b),
        ("社群廣告", 1200 + 100 * b, 24 + 4 * c),
        ("影音廣告", 0, 0),
    ]
    threshold = 2.5 + 0.1 * c

    render_ad_summary(student_id, campaign_list, threshold)
    print(f"預設門檻測試：{ad_report(1000, 30)}")
    print(f"零點擊測試：{ad_report(1000, 0)}")


if __name__ == "__main__":
    main()
