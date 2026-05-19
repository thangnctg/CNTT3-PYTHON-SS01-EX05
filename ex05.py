# --- Khoi Khoi tao ---
print("==========================================")
print("  KHAI BAO Y TE TU PHUC VU       ")
print(" BỆNH VIỆN ĐA KHOA 'SỨC KHỎE VÀNG'      ")
print("==========================================")
print("Vui lòng nhập thông tin theo hướng dẫn bên dưới.\n")

# --- Khoi Thu thap du lieu ---
patient_name = input("1. Nhập họ và tên (Ví dụ: Nguyễn Văn A): ")
patient_id = input("2. Nhập mã bệnh nhân (Ví dụ: BN9901): ")

# Sử dụng prompt chi tiết để tránh người dùng nhập sai định dạng
temp_input = input("3. Nhập nhiệt độ cơ thể hiện tại (Ví dụ: 36.5): ")
heart_input = input("4. Nhập nhịp tim đo được (Ví dụ: 80): ")
weight_input = input("5. Nhập cân nặng hiện tại (Ví dụ: 65.2): ")

# --- Khoi Xu ly ep kieu ---
# Chuyển đổi dữ liệu sang dạng số để chuẩn hóa lưu trữ
body_temperature = float(temp_input)
heart_rate = int(heart_input)
body_weight = float(weight_input)

# --- Khoi Hien thi ---
print("\n" + "="*15 + " PHIẾU KHÁM BỆNH ĐIỆN TỬ " + "="*15)
print(f"Họ và tên     : {patient_name.upper()}")
print(f"Mã bệnh nhân  : {patient_id}")
print(f"Nhiệt độ      : {body_temperature} °C")
print(f"Nhịp tim      : {heart_rate} bpm")
print(f"Cân nặng      : {body_weight} kg")
print("="*55)
print("Vui lòng cầm phiếu này đến quầy điều dưỡng. Xin cảm ơn!")

# --- kiem tra du lieu log ---
print("\n[LOG HỆ THỐNG - KIỂM TRA DỮ LIỆU]")
print(f"patient_name: {type(patient_name)}")
print(f"patient_id: {type(patient_id)}")
print(f"body_temperature: {type(body_temperature)}")
print(f"heart_rate: {type(heart_rate)}")
print(f"body_weight: {type(body_weight)}")