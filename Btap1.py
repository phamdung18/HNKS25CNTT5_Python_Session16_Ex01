#sau khi chuỗi được tạo ra, nội dung của nó không thể bị thay đổi trực tiếp
#raw_diagnosis = raw_diagnosis.strip().title()
#extend() thêm từng phần tử của một iterable vào list
#Dùng append(), append() sẽ thêm nguyên vẹn một phần tử vào cuối danh sách

# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]


def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list
new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)