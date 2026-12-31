GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    if not stock:
        raise ValueError("stock rỗng")
    return low_stock(stock, threshold)


def low_stock_v4(stock, threshold):
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


def groups_of(case):
    args, expected = case
    stock, threshold = args
    found = set()

    if len(stock) == 0:
        found.add("rỗng")
    if len(stock) == 1:
        found.add("một phần tử")
    quantities = [quantity for code, quantity in stock]
    if len(quantities) != len(set(quantities)):
        found.add("có trùng")
    if len(stock) >= 2:
        codes = [code for code, quantity in stock]
        if codes == sorted(codes) or codes == sorted(codes, reverse=True):
            found.add("đã xếp hoặc đảo ngược")
    if stock and not expected:
        found.add("không tồn tại")

    return [group for group in GROUPS if group in found]


def missing_groups(cases):
    covered = set()
    for case in cases:
        covered.update(groups_of(case))
    return [group for group in GROUPS if group not in covered]


def first_kill(cases, func):
    for number, (args, expected) in enumerate(cases, start=1):
        stock_copy = list(args[0])
        copied_args = (stock_copy, *args[1:])
        try:
            actual = func(*copied_args)
        except Exception:
            return number
        if actual != expected:
            return number
    return None


def table_report(cases, reference, buggy):
    lines = []
    reference_kill = first_kill(cases, reference)
    if reference_kill is None:
        reference_status = "đạt cả"
    else:
        reference_status = f"sai ở dòng {reference_kill}"
    lines.append(f"  {len(cases)} dòng, bản đúng: {reference_status}")

    missing = missing_groups(cases)
    missing_text = ", ".join(missing) if missing else "không"
    lines.append(f"  nhóm còn thiếu: {missing_text}")

    for number, func in enumerate(buggy, start=1):
        killed_at = first_kill(cases, func)
        result = "LỌT" if killed_at is None else f"bị bắt ở dòng {killed_at}"
        lines.append(f"  bản lỗi {number}: {result}")

    return lines


WEAK = [
    (([("SP01", 2), ("SP02", 7), ("SP03", 9)], 5), ["SP01"]),
    (([("SP01", 3), ("SP02", 8)], 5), ["SP01"]),
]

CASES = [
    (([], 5), []),  # Nhóm rỗng; bắt bản lỗi 3.
    (([("SP01", 2)], 5), ["SP01"]),  # Nhóm một phần tử; kiểm tra ngưỡng thường.
    (([("SP01", 2), ("SP02", 5), ("SP03", 8)], 5), ["SP01"]),  # Nhóm đã xếp; bắt bản lỗi 1 tại giá bằng ngưỡng.
    (([("SP04", 0), ("SP03", 2), ("SP02", 2), ("SP01", 8)], 5), ["SP02", "SP03", "SP04"]),  # Nhóm có trùng và đảo ngược; bắt bản lỗi 2 và 4.
    (([("SP01", 6), ("SP02", 8)], 5), []),  # Nhóm không tồn tại; không có mã nào dưới ngưỡng.
]

BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(line)
