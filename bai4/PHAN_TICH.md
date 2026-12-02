# PHAN TICH - TGDD SALES BOARD CLI

## Input / Output

- Xem bang: nhap 1 hoac 2; in bang goc hoac bang xep hang. Neu rong, thong bao chua co nhan vien.
- Cap nhat: nhap ma va doanh so nguyen duong, hoac ma can xoa. In ket qua. Ma sai, so sai: bao loi, khong doi bang.
- Cao nhat va thap nhat: nhan danh sach, tra ve hai nhan vien. Bang nhau lay nguoi dung truoc. Bang rong tra ve hai gia tri None.
- Thong ke: nhap nguong KPI nguyen duong, dem doanh so >= nguong; hoac tinh trung binh va hien thi mot chu so thap phan. Bang rong khong chia cho 0.
- Thoat: in loi chao va ket thuc. Menu sai: bao loi va quay lai menu.

## Luong chuong trinh

1. Tao ban sao du lieu mau.
2. In menu va doc lua chon.
3. Kiem tra menu phu, ma va so lieu truoc khi cap nhat.
4. Goi ham nghiep vu, in ket qua hoac thong bao loi.
5. Lap lai den khi chon 5.

## Xep hang

sort() thay doi thu tu danh sach goc; sorted() tao danh sach moi, giu bang goc. Ca hai deu sap xep on dinh trong Python. sorted() can O(n) bo nho phu; sort() cung co the can O(n) bo nho tam cho thuat toan sap xep. Chon sorted() de bao toan thu tu cham cong. Thoi gian xau nhat O(n log n).

## Cao nhat va thap nhat

Khoi tao hai bien bang nhan vien dau tien. Duyet mot lan, cap nhat khi lon hon hoac nho hon nghiem ngat. Thoi gian O(n), bo nho phu O(1). Sap xep roi lay dau cuoi ton O(n log n) trong truong hop xau nhat va co the khong giu dung quy tac bang nhau.

## Do phuc tap

- Xem bang goc: O(n), xep hang O(n log n).
- Tim ma, cong doanh so, xoa: O(n).
- Cao nhat va thap nhat: O(n), bo nho O(1).
- Dem KPI, tinh trung binh: O(n), bo nho O(1).
