shop_name = ""
product_name = ""
description = ""
category = ""
keywords = ""
discount_codes = ""

while True:

    print("\n+=======================================================+")
    print("|         HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM           |")
    print("+=======================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê      |")
    print("| 2. Chuẩn hóa tên shop                                |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                       |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả          |")
    print("| 5. Thoát chương trình                                |")
    print("+=======================================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    match choice:

        case 1:

            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ")

            description = input("Nhập mô tả sản phẩm: ")

            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ")

            keywords = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            )

            keyword_list = keywords.split(",")

            keyword_result = ""
            keyword_count = 0

            for keyword in keyword_list:

                keyword = keyword.strip()

                if keyword != "":

                    keyword_count += 1

                    if keyword_result == "":
                        keyword_result = keyword
                    else:
                        keyword_result += ", " + keyword

            print("\n========== BÁO CÁO THỐNG KÊ ==========")

            print("Tên shop:",
                  shop_name.strip())

            print("Tên sản phẩm:",
                  product_name.strip().title())

            print("Mô tả sản phẩm:",
                  description.strip())

            print("Độ dài mô tả:",
                  len(description.strip()))

            print("Danh mục:",
                  category.strip().lower())

            print("Danh sách từ khóa:",
                  keyword_result)

            print("Số lượng từ khóa:",
                  keyword_count)

            print("Mô tả chữ thường:",
                  description.strip().lower())

            print("Mô tả chữ hoa:",
                  description.strip().upper())

        case 2:

            if shop_name.strip() == "":
                print("Chưa có dữ liệu shop")
                continue

            normalized_shop = shop_name.strip().lower()

            while "  " in normalized_shop:
                normalized_shop = normalized_shop.replace("  ", " ")

            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop

            print("Tên shop ban đầu:", shop_name)
            print("Tên shop chuẩn hóa:", normalized_shop)

        case 3:

            code = input("Nhập mã giảm giá: ").strip()

            if code == "":
                print("Mã giảm giá không được rỗng")

            elif " " in code:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(code) < 6 or len(code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")

            elif not code.isupper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            elif not code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:

                print("Mã giảm giá hợp lệ")

                if discount_codes == "":
                    discount_codes = code
                else:
                    discount_codes += ", " + code

                print("Danh sách mã giảm giá:")
                print(discount_codes)

        case 4:

            if description.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue

            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")

            count = description.count(old_keyword)

            if count == 0:
                print("Không tìm thấy từ khóa trong mô tả")

            else:

                description = description.replace(
                    old_keyword,
                    new_keyword
                )

                print("Số lần xuất hiện của từ khóa:",
                      count)

                print("Mô tả sau khi thay thế:")
                print(description)

        case 5:

            print("Thoát chương trình")
            break