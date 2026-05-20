# Phân tích:
# - Dùng if/else
# - Hóa đơn >= 500,000 VND: Chiết khấu 10% tổng giá trị.
# - Hóa đơn < 500,000 VND : Chiết khấu 0%.
total_bill_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_bill_amount >= 500000:
    discount_rate = 0.1
else:
    discount_rate = 0

discount_amount = total_bill_amount * discount_rate
final_payable_amount = total_bill_amount - discount_amount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount_amount} VND")
print(f"Tổng tiền khách phải trả: {final_payable_amount} VND")