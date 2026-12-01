def total_pages(n_orders, size):
    return (n_orders + size - 1) // size


def get_page(orders, page, size):
    if page < 1 or size <= 0:
        return []

    newest_first = orders[::-1]
    start = (page - 1) * size

    return newest_first[start:start + size]


orders = ["DH8001", "DH8002", "DH8003", "DH8004",
          "DH8005", "DH8006", "DH8007"]

print("Số trang:", total_pages(len(orders), 3))
print("Trang 1:", get_page(orders, 1, 3))
print("Trang 2:", get_page(orders, 2, 3))
print("Trang 3:", get_page(orders, 3, 3))
print("Trang 0:", get_page(orders, 0, 3))
print("Trang 4:", get_page(orders, 4, 3))