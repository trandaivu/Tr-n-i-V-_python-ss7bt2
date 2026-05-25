# transaction.strip() không thay đổi chuỗi gốc vì string trong Python là bất biến. Muốn thay đổi phải gán lại.
# transaction = transaction.strip()
# Chuỗi giao dịch được phân tách bằng ký tự |.
# transaction.split("-") là sai vì dấu - chỉ nằm trong mã khóa học PYTHON-01, không phải dấu phân cách dữ liệu.
# Khi split sai:
# Dữ liệu bị tách lệch.
# parts[0], parts[1]... không còn đúng vị trí.
# Sau khi split("|"), mỗi phần vẫn còn khoảng trắng nên cần .strip() từng phần.
# amount ban đầu là chuỗi nên cần đổi sang số bằng int() trước khi định dạng tiền.

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# Xóa khoảng trắng đầu cuối
transaction = transaction.strip()

# Tách chuỗi đúng delimiter
parts = transaction.split("|")

# Chuẩn hóa dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# Hiển thị kết quả
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,}", "VND")
print("Trạng thái:", status)