# # Hàm tính tổng tiền đơn hàng
# def calculate_final_price(price, discount, shipping_fee):
# total = price - (price * discount) + shipping_fee
# print("Đã tính xong tổng tiền:", total)
# # Hàm đang kết thúc tại đây
# # Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# # Gọi hàm để tính tiền
# order_total = calculate_final_price(100000, 15000, 0.1)
# # Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
# final_payment = order_total + 5000
# print("Khách hàng cần thanh toán:", final_payment)
'''
Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số nào? Giá trị 0.1 đang được gán cho tham số nào?
giá trị 15000 đang được gán cho discount, giá trị 0.1 đang được gán cho shipping_fee

Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch như thế nào khiến kết quả in ra là một số âm? (Gợi ý: giải thích phép nhân đang diễn ra).
do gán sai nên phép nhân trở thành price * discount = 100000 * 15000 = 1500000000. công thức tính tổng tiền thành 100000 - 1500000000 + 0.1 nên kết quả ra số âm khổng lồ

Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError?
vì cố tình thực hiện phép cộng giữa một biến có kiểu dữ liệu NoneType và một số nguyên int

Biến order_total đang mang giá trị gì? Tại sao nó lại mang giá trị đó?
mang giá trị None, vì hàm calculate_final_price chỉ in kết quả ra màn hình chứ không có từ khóa return để trả về giá trị

Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là gì?
print(total) chỉ hiển thị giá trị ra màn hình console, còn return total giúp hàm trả về giá trị đó để lưu trữ vào biến hoặc thực hiện các tính toán tiếp theo trong chương trình

Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính xác thay vì gây lỗi?
thay thế dòng lệnh print("Đã tính xong tổng tiền:", total) bằng lệnh return total
'''

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000

print("khách hàng cần thanh toán:", final_payment)