print("=== HỆ THỐNG THỐNG KÊ HỌC VIÊN RIKKEI EDUCATION ===")

# Duyệt từng chi nhánh
for branch in range(1, 4):

    # RESET tổng học viên cho từng chi nhánh
    total_students = 0

    print(f"\n===== CHI NHÁNH {branch} =====")

    # Duyệt các lớp trong chi nhánh
    for classroom in range(1, 4):

        students = int(input(f"Nhập số học viên lớp {classroom}: "))

        # Cộng dồn học viên trong chi nhánh hiện tại
        total_students += students

    # Hiển thị kết quả từng chi nhánh
    print(f"Chi nhánh {branch}: {total_students} học viên")

    # Chi nhánh 1 đúng vì:
# total_students ban đầu = 0
# 30 + 25 + 28 = 83

# Chi nhánh 2 sai vì:
# total_students không reset về 0
# Hệ thống lấy:
# 83 + 20 + 22 + 18 = 143
# Trong khi đúng phải là:
# 20 + 22 + 18 = 60

# Chi nhánh 3 sai vì:
# total_students tiếp tục = 143
# Hệ thống lấy:
# 143 + 35 + 32 + 30 = 240
# Trong khi đúng phải là:
# 35 + 32 + 30 = 97

# Nguyên nhân:
# total_students không reset khi sang chi nhánh mới.