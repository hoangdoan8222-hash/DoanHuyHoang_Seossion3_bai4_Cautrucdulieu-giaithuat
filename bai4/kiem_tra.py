import unittest
import subprocess
import sys
from pathlib import Path
from doanh_so import *

class Tests(unittest.TestCase):
    def test_copy(self):
        s = make_staff(); s[0][2] = 0
        self.assertEqual(make_staff()[0][2], 120)
    def test_rank(self):
        s = make_staff(); old = make_staff()
        self.assertEqual([r[0] for r in rank_staff(s)], ['NV03','NV01','NV02','NV04','NV05'])
        self.assertEqual(s, old)
    def test_update(self):
        s = make_staff(); self.assertEqual(add_sales(s,'nv01',10),130)
        for value in (0,-2,2.5,'abc',''):
            with self.assertRaises(ValueError): add_sales(s,'NV01',value)
        self.assertEqual(s[0][2],130)
    def test_remove(self):
        s = make_staff(); remove_staff(s,'NV01'); self.assertEqual(len(s),4)
        with self.assertRaises(ValueError): remove_staff(s,'NV01')
    def test_extremes(self):
        s = make_staff(); self.assertEqual(best_and_worst(s),(s[2],s[4]))
        self.assertEqual(best_and_worst(s[1:2]+s[3:4]),(s[1],s[1]))
        self.assertEqual(best_and_worst([]),(None,None))
    def test_stats(self):
        s = make_staff(); self.assertEqual(count_kpi(s,95),4)
        self.assertEqual(average_sales(s),104)
        self.assertEqual(average_sales([]),0)
        with self.assertRaises(ValueError): count_kpi(s,0)
    def test_cli(self):
        p = subprocess.run([sys.executable,str(Path(__file__).with_name('main.py'))],input='1\n2\n3\n4\n1\n100\n4\n2\n2\n1\nNV01\nabc\n9\n5\n',text=True,capture_output=True,timeout=10)
        self.assertEqual(p.returncode,0)
        for msg in ['Cao nhat: NV03','Dat KPI 100 trieu: 2/5','104,0 trieu','Loi: Doanh so phai la so nguyen duong','Lua chon khong hop le,','Da chot bang doanh so. Tam biet!']:
            self.assertIn(msg,p.stdout)

if __name__ == '__main__': unittest.main(verbosity=2)
