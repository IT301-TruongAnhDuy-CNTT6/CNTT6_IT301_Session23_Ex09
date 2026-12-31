from bang_test_ton_kho import (
    BUGGY,
    CASES,
    GROUPS,
    WEAK,
    first_kill,
    groups_of,
    low_stock,
    low_stock_v1,
    low_stock_v2,
    low_stock_v3,
    low_stock_v4,
    missing_groups,
    table_report,
)


def test_low_stock_filters_strictly_and_sorts_codes():
    stock = [("C", 1), ("A", 0), ("B", 5)]
    assert low_stock(stock, 5) == ["A", "C"]


def test_groups_of_finds_multiple_groups_in_group_order():
    case = (([("C", 6), ("B", 6), ("A", 6)], 5), [])
    assert groups_of(case) == ["có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def test_missing_groups_for_weak_table():
    assert missing_groups(WEAK) == ["rỗng", "một phần tử", "có trùng", "không tồn tại"]


def test_first_kill_returns_first_failing_row_for_each_bug():
    assert [first_kill(CASES, func) for func in BUGGY] == [3, 4, 1, 4]


def test_first_kill_catches_exception_and_continues_between_rows():
    assert first_kill(CASES, low_stock_v3) == 1
    assert first_kill(WEAK, low_stock_v3) is None


def test_first_kill_passes_a_copy_of_stock():
    original = [("A", 1), ("B", 7)]

    def destructive(stock, threshold):
        stock.clear()
        return []

    cases = [((original, 5), [])]
    assert first_kill(cases, destructive) is None
    assert original == [("A", 1), ("B", 7)]


def test_table_report_for_weak_table():
    assert table_report(WEAK, low_stock, BUGGY) == [
        "  2 dòng, bản đúng: đạt cả",
        "  nhóm còn thiếu: rỗng, một phần tử, có trùng, không tồn tại",
        "  bản lỗi 1: LỌT",
        "  bản lỗi 2: LỌT",
        "  bản lỗi 3: LỌT",
        "  bản lỗi 4: LỌT",
    ]


def test_table_report_for_strong_cases():
    assert table_report(CASES, low_stock, BUGGY) == [
        "  5 dòng, bản đúng: đạt cả",
        "  nhóm còn thiếu: không",
        "  bản lỗi 1: bị bắt ở dòng 3",
        "  bản lỗi 2: bị bắt ở dòng 4",
        "  bản lỗi 3: bị bắt ở dòng 1",
        "  bản lỗi 4: bị bắt ở dòng 4",
    ]


def test_cases_cover_all_groups_and_kill_all_buggy_versions():
    assert missing_groups(CASES) == []
    assert [first_kill(CASES, func) for func in (low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4)] == [3, 4, 1, 4]
    assert GROUPS == ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]
