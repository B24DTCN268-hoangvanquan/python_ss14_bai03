students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def find_student_by_id(student_id, list_student):
    for idx, student in enumerate(list_student):
        if student_id == student["student_id"]:
            return idx
    return None

def validate_score(score_input): 
    try:
        score = float(score_input)
        return 0 <= score <= 10
    except ValueError:
        return False

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def add_student(student_list):
    while True:
        ma = input("Nhập mã học sinh: ").strip().upper()
        if find_student_by_id(ma, student_list) is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập lại!")
            continue
        name_new = input("Nhập tên học viên: ").strip().title()
        if not name_new:
            print("Tên học viên không được để trống!")
            continue
        while True:
            math_new = input("Nhập điểm Toán: ")
            if not validate_score(math_new):
                print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
                continue
            eng_new = input("Nhập điểm Tiếng Anh: ")
            if not validate_score(eng_new):
                print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
                continue
            student_list.append({
                "student_id": ma,
                "name": name_new,
                "math_score": float(math_new),
                "english_score": float(eng_new)
            })
            print("Đã thêm thành công!")
            return

def update_score(student_list):
    ma = input("Nhập mã học viên: ").strip().upper()
    idx = find_student_by_id(ma, student_list)
    if idx is None:
        print(f"Không tìm thấy học viên mang mã {ma}!")
        return
    while True:
        math_new = input("Nhập điểm Toán mới: ")
        if not validate_score(math_new):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
            continue
        eng_new = input("Nhập điểm Tiếng Anh mới: ")
        if not validate_score(eng_new):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10.")
            continue
        student_list[idx]["math_score"] = float(math_new)
        student_list[idx]["english_score"] = float(eng_new)
        print("Cập nhật điểm thành công!")
        break

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        for i, s in enumerate(student_list, start=1):
            print(f"{i}. Mã: {s['student_id']} | Tên: {s['name']} | Toán: {s['math_score']} | Anh: {s['english_score']}")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
    else:
        for s in student_list:
            avg = (s["math_score"] + s["english_score"]) / 2
            rank = get_rank(avg)
            print(f"Mã: {s['student_id']} | Tên: {s['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

# ===== Main Flow =====
if __name__ == "__main__":
    while True:
        choice_input = input("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
Lựa chọn của bạn: """).strip()

        if not choice_input.isdigit():
            print("Lựa chọn không hợp lệ - vui lòng nhập lại!")
            continue

        choice = int(choice_input)

        match choice:
            case 1:
                display_students(students)
            case 2:
                add_student(students)
            case 3:
                update_score(students)
            case 4:
                evaluate_students(students)
            case 5:
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ - vui lòng nhập lại!")
