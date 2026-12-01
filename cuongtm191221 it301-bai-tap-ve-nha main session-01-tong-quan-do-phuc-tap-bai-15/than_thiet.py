"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về danh sách khách thân thiết bằng phương pháp count()."""

    normalized_buyers = [b.strip().upper() for b in buyers]

    result = []

    for b in normalized_buyers:
        if b not in result and normalized_buyers.count(b) >= min_orders:
            result.append(b)

    result.sort()

    return result


def loyal_customers_fast(buyers, min_orders):
    normalized_buyers = sorted(b.strip().upper() for b in buyers)

    result = []

    if not normalized_buyers:
        return result

    current_buyer = normalized_buyers[0]
    count = 1

    for i in range(1, len(normalized_buyers)):

        if normalized_buyers[i] == current_buyer:
            count += 1

        else:
            if count >= min_orders:
                result.append(current_buyer)

            current_buyer = normalized_buyers[i]
            count = 1

    if count >= min_orders:
        result.append(current_buyer)

    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
