'''
Phân tích thiết kế hàm

calculate_average(student)
Input: student (dictionary chứa thông tin sinh viên).
Output: Điểm trung bình kiểu float.
Pseudocode:
    Lấy điểm Toán, Lý, Hóa.
    Tính tổng 3 môn.
    Chia cho 3.
    Trả về điểm trung bình.

get_rank(avg)
Input: avg (điểm trung bình kiểu float).
Output: Học lực kiểu str.
Pseudocode:
    Nếu avg >= 8 → Giỏi.
    Nếu avg >= 6.5 → Khá.
    Nếu avg >= 5 → Trung bình.
    Ngược lại → Yếu.
    Trả về kết quả.

display_grades(records)
Input: records (list các dictionary).
Output: None.
Pseudocode:
    Kiểm tra danh sách rỗng.
    Duyệt từng sinh viên.
    Tính ĐTB bằng calculate_average().
    Xếp loại bằng get_rank().
    Hiển thị bảng điểm.

check_score()
Input: Không có.
Output: Điểm hợp lệ kiểu float.
Pseudocode:
    Nhập điểm.
    Kiểm tra kiểu dữ liệu.
    Kiểm tra khoảng từ 0 đến 10.
    Nếu hợp lệ thì trả về.

find_student_by_id(records, student_id)
Input:
records: danh sách sinh viên.
student_id: mã sinh viên.
Output: Dictionary sinh viên hoặc None.
Pseudocode:
    Duyệt danh sách.
    So sánh mã sinh viên.
    Nếu tìm thấy trả về sinh viên.
    Không tìm thấy trả về None.

update_student_score(records)
Input: records.
Output: None.
Pseudocode:
    Nhập mã sinh viên.
    Chuẩn hóa mã.
    Tìm sinh viên.
    Nếu không có thì báo lỗi.
    Chọn môn học.
    Nhập điểm mới.
    Cập nhật điểm.
    Thông báo thành công.

generate_report(records)
Input: records.
Output: None.
Pseudocode:
    Kiểm tra danh sách rỗng.
    Duyệt danh sách.
    Tính ĐTB.
    Đếm số sinh viên đỗ và trượt.
    Tính tỷ lệ phần trăm.
    Hiển thị báo cáo.

find_valedictorian(records)
Input: records.
Output: None.
Pseudocode:
    Kiểm tra danh sách rỗng.
    Tìm sinh viên có ĐTB cao nhất.
    Hiển thị thông tin thủ khoa.

'''

student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def get_rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def check_score():
    while True:
        try:
            score = float(input("Nhập điểm mới: ").strip())

            if 0 <= score <= 10:
                return score

            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def find_student_by_id(records, student_id):
    for student in records:
        if student["student_id"] == student_id:
            return student

    return None


def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = get_rank(avg)

        print(
            f"{index}. [{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )

    print("---------------------------")


def update_student_score(records):
    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    student = find_student_by_id(records, student_id)

    if student is None:
        print(
            f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!"
        )
        return

    while True:
        subject = input(
            "Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "
        ).strip()

        match subject:
            case "1":
                student["math"] = check_score()
                print(
                    f">> Đã cập nhật điểm Toán của sinh viên "
                    f"'{student['name']}' thành {student['math']}."
                )
                break

            case "2":
                student["physics"] = check_score()
                print(
                    f">> Đã cập nhật điểm Lý của sinh viên "
                    f"'{student['name']}' thành {student['physics']}."
                )
                break

            case "3":
                student["chemistry"] = check_score()
                print(
                    f">> Đã cập nhật điểm Hóa của sinh viên "
                    f"'{student['name']}' thành {student['chemistry']}."
                )
                break

            case _:
                print("Lựa chọn môn học không hợp lệ!")


def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    pass_count = 0
    fail_count = 0

    for student in records:
        avg = calculate_average(student)

        if avg >= 5:
            pass_count += 1
        else:
            fail_count += 1

    total = len(records)

    pass_percent = (pass_count / total) * 100
    fail_percent = (fail_count / total) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn (ĐTB >= 5.0): "
        f"{pass_count} sinh viên "
        f"(Chiếm {pass_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt (ĐTB < 5.0): "
        f"{fail_count} sinh viên "
        f"(Chiếm {fail_percent:.2f}%)"
    )
    print("----------------------")


def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    highest_avg = calculate_average(top_student)

    for student in records:
        avg = calculate_average(student)

        if avg > highest_avg:
            highest_avg = avg
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(f"Điểm Trung Bình: {highest_avg:.2f}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!"
    )
    print("--------------------------")


while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
""")

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")