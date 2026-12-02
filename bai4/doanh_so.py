SAMPLE_STAFF = [['NV01','Nguyen Hai',120],['NV02','Tran Mai',95],['NV03','Le Phong',150],['NV04','Pham Quynh',95],['NV05','Do Khoa',60]]

def make_staff():
    return [row.copy() for row in SAMPLE_STAFF]

def find_staff(staff, code):
    code = code.strip().upper()
    for row in staff:
        if row[0] == code:
            return row
    raise ValueError(f'Khong co nhan vien {code}')

def positive(value, label):
    if type(value) is not int or value <= 0:
        raise ValueError(f'{label} phai la so nguyen duong')
    return value

def add_sales(staff, code, amount):
    row = find_staff(staff, code)
    row[2] += positive(amount, 'Doanh so')
    return row[2]

def remove_staff(staff, code):
    staff.remove(find_staff(staff, code))

def rank_staff(staff):
    # Tao danh sach moi, giu nguyen bang goc.
    return sorted(staff, key=lambda row: -row[2])

def best_and_worst(staff):
    if not staff:
        return None, None
    best = worst = staff[0]
    # Chi duyet mot lan, giu nguoi dung truoc khi bang nhau.
    for row in staff:
        if row[2] > best[2]:
            best = row
        if row[2] < worst[2]:
            worst = row
    return best, worst

def count_kpi(staff, threshold):
    positive(threshold, 'Nguong KPI')
    return sum(row[2] >= threshold for row in staff)

def average_sales(staff):
    return sum(row[2] for row in staff) / len(staff) if staff else 0
