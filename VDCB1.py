# (1) Phân tích lỗi
# Dò luồng thực thi của chương trình (trace code) với test case heart_rate = 135.
# luồng thực thi 
# B1: Dùng if kiểm tra điều kiện heart_rate > 120 thì ở mức độ red
# B2: Dùng elif kiểm tra điều kiện heart_rate > 100 thì mức độ yellow
# B3: Dùng elif kiểm tra điều kiện heart_rate > 60 thì ở mức blue
# B4: Dùng else cho các heart_rate còn lại thì ở mức độ green

# Giải thích khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-else.
# Khái niệm luồng thực thi từ trên xuống là: Python sẽ chạy chương trình từ trên xuống dưới lúc đó sẽ đọc từ if trước nếu if không thỏa mãn điều 
# kiện thì nó nó sẽ chạy xuống elif và đọc nó tương tự cho else.

# Chỉ ra nguyên nhân tại sao khối lệnh RED bị bỏ qua.
# Khối red bị bỏ qua là do đặt sai vị trí việc heart_rate = 135 vừa thỏa mãn điều kiện heart_rate > 120 vừa thỏa mãn heart_rate > 100 vì thê
# đặt điều kiện heart_rate > 100 ở if sẽ gây ra lỗi logic trầm trọng

# (2) Sửa lỗi
# Sửa lại code sao cho đúng với các trường hợp.
# Đảm bảo hệ thống phân loại chính xác tất cả các mức độ nhịp tim theo đúng quy tắc y khoa.

print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition ! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
