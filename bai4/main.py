from doanh_so import *

def read_positive(prompt, label):
    try:
        value = int(input(prompt))
    except ValueError:
        raise ValueError(f'{label} phai la so nguyen duong')
    return positive(value, label)

def format_row(row):
    return f'{row[0]} | {row[1]} | {row[2]} trieu'

def main():
    staff = make_staff()
    while True:
        print('\n===== TGDD QUAN 7 - DOANH SO THANG =====\n1. Xem bang doanh so\n2. Cap nhat nhan vien\n3. Cao nhat va thap nhat\n4. Thong ke\n5. Thoat')
        choice = input('Chon chuc nang (1-5): ').strip()
        try:
            if choice == '5':
                print('Da chot bang doanh so. Tam biet!')
                break
            if choice in ('1','3','4') and not staff:
                print('Chua co nhan vien nao.')
                continue
            if choice == '1':
                print('1. Theo thu tu trong bang  2. Xep hang doanh so')
                sub = input('Chon cach xem: ').strip()
                if sub not in ('1','2'):
                    print('Lua chon khong hop le.')
                    continue
                for i, row in enumerate(staff if sub == '1' else rank_staff(staff), 1):
                    print(f'{i}. {format_row(row)}')
            elif choice == '2':
                print('1. Cong doanh so  2. Xoa nhan vien')
                sub = input('Chon cap nhat: ').strip()
                if sub not in ('1','2'):
                    print('Lua chon khong hop le.')
                    continue
                code = input('Ma nhan vien: ').strip().upper()
                find_staff(staff, code)
                if sub == '1':
                    amount = read_positive('Doanh so don moi (trieu): ', 'Doanh so')
                    print(f'Doanh so moi: {add_sales(staff, code, amount)} trieu.')
                else:
                    remove_staff(staff, code)
                    print(f'Da xoa nhan vien {code}.')
            elif choice == '3':
                best, worst = best_and_worst(staff)
                print('Cao nhat: ' + format_row(best))
                print('Thap nhat: ' + format_row(worst))
            elif choice == '4':
                print('1. So nhan vien dat KPI  2. Doanh so trung binh')
                sub = input('Chon thong ke: ').strip()
                if sub == '1':
                    kpi = read_positive('Nguong KPI (trieu): ', 'Nguong KPI')
                    print(f'Dat KPI {kpi} trieu: {count_kpi(staff, kpi)}/{len(staff)} nhan vien.')
                elif sub == '2':
                    avg = f'{average_sales(staff):.1f}'.replace('.', ',')
                    print(f'Doanh so trung binh: {avg} trieu')
                else:
                    print('Lua chon khong hop le.')
            else:
                print('Lua chon khong hop le, vui long nhap so tu 1 den 5.')
        except ValueError as error:
            print(f'Loi: {error}')

if __name__ == '__main__':
    main()
