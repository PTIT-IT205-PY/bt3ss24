import re
import sys


class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id: str, name: str):
        self.card_id = card_id.strip().upper()
        self.name = " ".join(name.strip().split()).title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self) -> int:
        return self.__points

    @property
    def tier(self) -> str:
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id: str) -> bool:
        return bool(re.match(r"^RC\d{2}$", card_id))

    @classmethod
    def update_point_value(cls, new_value: int) -> None:
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount: float) -> int:
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        if self.__points >= 100:
            self.__tier = "VIP"
        return points_earned

    def redeem_points(self, points_to_use: int) -> int:
        if points_to_use <= 0 or points_to_use > self.__points:
            return -1
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return discount


def find_card(card_id: str, database: list) -> MemberCard:
    clean_id = card_id.strip().upper()
    for card in database:
        if card.card_id == clean_id:
            return card
    return None


def display_menu() -> None:
    print("===== HỆ THỐNG THÈ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]
cards_database[0].earn_points(1500000)
cards_database[1].earn_points(200000)

while True:
    display_menu()
    try:
        choice = int(input("Chọn chức năng (1-6): ").strip())
    except ValueError:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 6.")
        continue

    if choice == 1:
        print("--- DANH SÁCH THẺ THÀNH VIÊN ---")
        for index, card in enumerate(cards_database, start=1):
            print(f"{index}. Mã: {card.card_id:<4} | Tên: {card.name:<16} | "
                  f"Điểm: {card.points:<3} | Hạng: {card.tier}")

    elif choice == 2:
        print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
        card_id = input("Nhập mã thẻ: ").strip()
        
        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ! Quy định bắt đầu bằng RC và kèm 2 chữ số (VD: RC01).")
            continue
            
        if find_card(card_id, cards_database):
            print("Mã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
            continue
            
        name = input("Nhập tên khách hàng: ")
        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)
        print("Đăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {new_card.card_id}")
        print(f"Tên khách hàng: {new_card.name}")
        print(f"Điểm ban đầu: {new_card.points}")
        print(f"Hạng thẻ: {new_card.tier}")

    elif choice == 3:
        print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
        card_id = input("Nhập mã thẻ: ")
        card = find_card(card_id, cards_database)
        if not card:
            print("Không tìm thấy thẻ thành viên!")
            continue
            
        try:
            bill_amount = float(input("Nhập tổng tiền hóa đơn: "))
            if bill_amount < 0:
                print("Số tiền hóa đơn không được âm!")
                continue
        except ValueError:
            print("Vui lòng nhập số tiền hợp lệ!")
            continue
            
        old_tier = card.tier
        earned = card.earn_points(bill_amount)
        print(f"Khách hàng: {card.name}")
        print(f"Hóa đơn: {bill_amount:,.0f} VNĐ")
        print(f"Số điểm được tích: {earned}")
        print(f"Tổng điểm hiện tại: {card.points}")
        
        if old_tier == "Standard" and card.tier == "VIP":
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == 4:
        print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
        print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        card_id = input("Nhập mã thẻ: ")
        card = find_card(card_id, cards_database)
        if not card:
            print("Không tìm thấy thẻ thành viên!")
            continue
            
        try:
            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
        except ValueError:
            print("Vui lòng nhập số điểm nguyên hợp lệ!")
            continue
            
        discount = card.redeem_points(points_to_use)
        if discount == -1:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {card.points}")
            print(f"Số điểm sau giao dịch: {card.points}")
        else:
            print(f"Đã trừ {points_to_use} điểm.")
            print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
            print(f"Số điểm còn lại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == 5:
        print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        try:
            new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
            if new_value <= 0:
                print("Tỷ giá phải lớn hơn 0!")
                continue
        except ValueError:
            print("Vui lòng nhập một số nguyên!")
            continue
            
        MemberCard.update_point_value(new_value)
        print("Cập nhật tỷ giá thành công!")
        print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

    elif choice == 6:
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 6.")