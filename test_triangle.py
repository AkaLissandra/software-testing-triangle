import unittest

# ==========================================
# 1. MÃ NGUỒN
# ==========================================
def classify_triangle(a, b, c):
    # Ràng buộc dữ liệu: a, b, c phải là số nguyên
    if not (isinstance(a, int) and isinstance(b, int) and isinstance(c, int)):
        return "Invalid Input"
        
    # Ràng buộc dữ liệu: nằm trong khoảng 1 đến 100
    if not (1 <= a <= 100 and 1 <= b <= 100 and 1 <= c <= 100):
        return "Invalid Input"

    # Ràng buộc logic: Tổng 2 cạnh phải lớn hơn cạnh còn lại
    if (a + b <= c) or (a + c <= b) or (b + c <= a):
        return "Not a Triangle"

    # Phân loại tam giác hợp lệ
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"


# ==========================================
# 2. BỘ KIỂM THỬ
# ==========================================
class TestTriangleClassification(unittest.TestCase):

    def test_TC_01(self):
        self.assertEqual(classify_triangle(0, 50, 50), "Invalid Input")

    def test_TC_02(self):
        self.assertEqual(classify_triangle(50, 101, 50), "Invalid Input")

    def test_TC_03(self):
        self.assertEqual(classify_triangle(100, 100, 200), "Invalid Input")

    def test_TC_04(self):
        self.assertEqual(classify_triangle(1, 2, 3), "Not a Triangle")

    def test_TC_05(self):
        self.assertEqual(classify_triangle(100, 2, 100), "Isosceles")

    def test_TC_06(self):
        self.assertEqual(classify_triangle(100, 100, 200), "Invalid Input")

    def test_TC_07(self):
        self.assertEqual(classify_triangle(1, 1, 1), "Equilateral")

    def test_TC_08(self):
        self.assertEqual(classify_triangle(50, 50, 50), "Equilateral")

    def test_TC_09(self):
        self.assertEqual(classify_triangle(100, 100, 100), "Equilateral")

    def test_TC_10(self):
        self.assertEqual(classify_triangle(100, 100, 1), "Isosceles")

    def test_TC_11(self):
        self.assertEqual(classify_triangle(100, 100, 99), "Isosceles")

    def test_TC_12(self):
        self.assertEqual(classify_triangle(3, 4, 5), "Scalene")

    def test_TC_13(self):
        self.assertEqual(classify_triangle(98, 99, 100), "Scalene")

    def test_TC_14(self):
        self.assertEqual(classify_triangle(10, 20, 100), "Not a Triangle")

if __name__ == '__main__':
    unittest.main(verbosity=2)