print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON -- ")
name_patient = input ("Nhập tên bệnh nhân : ")
# ép kiểu float ngay ở dong nhập dữ liệu để đảm bảo dữ liệu được lưu trữ đúng định dạng số thực
weight = float(input ("Nhập cân nặng bệnh nhân : "))

print(" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
# cân nặng đang để dạng chuỗi nên khi tính toán sẽ bị lỗi, cần chuyển về dạng số thực
# weight ko áp dụng kỹ thuật ép kiểu dữ liệu nên sẽ bị lỗi khi tính toán
print ("CẢNH BAO - Kiểu dữ Liệu dang lưu là : ", type(weight))