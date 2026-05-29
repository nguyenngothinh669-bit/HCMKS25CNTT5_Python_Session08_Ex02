shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords_string = ""
num_keywords = 0
vouchers_string = ""
while True:
    print("\n" + "=" * 57)
    print(f"|{'HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE':^55}|")
    print("=" * 57)
    print(f"| {'1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê':<54} |")
    print(f"| {'2. Chuẩn hóa tên Shop':<54} |")
    print(f"| {'3. Kiểm tra mã giảm giá hợp lệ':<54} |")
    print(f"| {'4. Tìm kiếm và thay thế từ khóa trong mô tả':<54} |")
    print(f"| {'5. Thoát chương trình':<54} |")
    print("=" * 57)

    choice = input("> Mời bạn nhập chọn chức năng (1-5): ").strip()

    if choice == "1":
        print("\n=== [1] NHẬP DỮ LIỆU SẢN PHẨM ===")

        while True:
            shop_name = input("- Nhập tên shop: ").strip()
            if shop_name:
                break
            print("[LỖI] Tên shop không được bỏ trống!")

        product_name = input("- Nhập tên sản phẩm: ").strip()

        while True:
            product_description = input("- Nhập mô tả sản phẩm: ").strip()
            if product_description:
                break
            print("[LỖI] Mô tả sản phẩm không được rỗng!")

        category = input("- Nhập danh mục sản phẩm: ").strip()

        raw_keywords = input("- Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

        while "  " in category:
            category = category.replace("  ", " ")
        category = category.lower()

        keywords_string = ""
        num_keywords = 0
        current_chunk = ""

        for char in raw_keywords + ",":
            if char == ",":
                cleaned_keyword = current_chunk.strip()
                while "  " in cleaned_keyword:
                    cleaned_keyword = cleaned_keyword.replace("  ", " ")

                if cleaned_keyword:
                    if keywords_string:
                        keywords_string += ", " + cleaned_keyword
                    else:
                        keywords_string = cleaned_keyword
                    num_keywords += 1
                current_chunk = ""
            else:
                current_chunk += char
        print("\n=== BÁO CÁO THỐNG KÊ SẢN PHẨM ===")
        print(f"Tên shop          : {shop_name}")
        print(f"Tên sản phẩm      : {product_name.title() if product_name else 'N/A'}")
        print(f"Mô tả sản phẩm    : {product_description}")
        print(f"Độ dài mô tả      : {len(product_description)} ký tự")
        print(f"Danh mục sản phẩm : {category if category else 'N/A'}")
        print(f"Danh sách từ khóa : {keywords_string if keywords_string else 'Trống'}")
        print(f"Số lượng từ khóa  : {num_keywords}")
        print(f"Mô tả (Chữ thường): {product_description.lower()}")
        print(f"Mô tả (Chữ hoa)   : {product_description.upper()}")
    elif choice == "2":
        print("\n=== [2] CHUẨN HÓA TÊN SHOP ===")
        if not shop_name:
            print("[THÔNG BÁO] Hệ thống chưa có dữ liệu sản phẩm. Vui lòng chạy Chức năng 1 trước!")
            continue

        print(f" -> Tên shop ban đầu: '{shop_name}'")

        normalized_shop = shop_name.strip()
        while "  " in normalized_shop:
            normalized_shop = normalized_shop.replace("  ", " ")
        normalized_shop = normalized_shop.lower()

        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        shop_name = normalized_shop
        print(f" -> Tên shop sau chuẩn hóa: '{shop_name}'")
    elif choice == "3":
        print("\n=== [3] KIỂM TRA MÃ GIẢM GIÁ ===")
        new_voucher = input("Nhập mã giảm giá cần kiểm tra: ").strip()

        voucher_error = ""

        if not new_voucher:
            voucher_error = "Mã giảm giá không được rỗng."
        elif " " in new_voucher:
            voucher_error = "Mã giảm giá không được chứa khoảng trắng."
        elif not (6 <= len(new_voucher) <= 12):
            voucher_error = "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự."
        elif not new_voucher.isupper():
            voucher_error = "Mã giảm giá phải được viết hoa toàn bộ."
        elif not new_voucher.isalnum():
            voucher_error = "Mã giảm giá chỉ được chứa chữ cái và chữ số."
        elif not new_voucher.startswith("SALE"):
            voucher_error = "Mã giảm giá phải bắt đầu bằng chuỗi SALE."

        if not voucher_error:
            print("[THÀNH CÔNG] Mã giảm giá hợp lệ.")

            if vouchers_string:
                vouchers_string += ", " + new_voucher
            else:
                vouchers_string = new_voucher

            print(f" -> Danh sách mã giảm giá hiện tại: [{vouchers_string}]")
        else:
            print(f"[THẤT BẠI] Mã không hợp lệ. Lý do: {voucher_error}")

    elif choice == "4":
        print("\n=== [4] TÌM KIẾM & THAY THẾ TỪ KHÓA ===")
        if not product_description:
            print("[THÔNG BÁO] Mô tả sản phẩm trống. Vui lòng chạy Chức năng 1 trước!")
            continue

        search_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")

        if search_word in product_description:
            occurrences = product_description.count(search_word)

            product_description = product_description.replace(search_word, replace_word)

            print(f"\n -> Số lần xuất hiện của từ khóa: {occurrences}")
            print(f" -> Mô tả sau khi thay thế:\n {product_description}")
        else:
            print(f"\n[THÔNG BÁO] Không tìm thấy từ khóa '{search_word}' trong mô tả sản phẩm.")

    elif choice == "5":
        print("\nThoát chương trình. Hẹn gặp lại bạn!")
        break
    else:
        print("[Lỗi] Lựa chọn không hợp lệ. Vui lòng nhập lại!")
