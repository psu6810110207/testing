import unittest
from src.algorithms import funnyString, alternatingCharacters, caesarCipher, gridChallenge, alternate
from src.service import ExternalAPI, HackerRankService

class TestHackerRankAlgorithms(unittest.TestCase):

    # --- Test Cases สำหรับ Funny String ---
    def test_funny_string_funny(self):
        self.assertEqual(funnyString("acxz"), "Funny")
        
    def test_funny_string_not_funny(self):
        self.assertEqual(funnyString("bcxz"), "Not Funny")

    # --- Test Cases สำหรับ Alternating Characters ---
    def test_alternating_characters_no_deletion(self):
        self.assertEqual(alternatingCharacters("ABABABAB"), 0)

    def test_alternating_characters_with_deletions(self):
        self.assertEqual(alternatingCharacters("AAAA"), 3)
        self.assertEqual(alternatingCharacters("AAABBB"), 4)

    # --- Test Cases สำหรับ Caesar Cipher ---
    def test_caesar_cipher_normal_shift(self):
        self.assertEqual(caesarCipher("middle-Outz", 2), "okffng-Qwvb")

    def test_caesar_cipher_wrap_around(self):
        self.assertEqual(caesarCipher("xyz", 3), "abc")

    # --- Test Cases สำหรับ Grid Challenge ---
    def test_grid_challenge_yes(self):
        grid = ["ebacd", "fghij", "olmkn", "trpqs", "xywuv"]
        self.assertEqual(gridChallenge(grid), "YES")

    def test_grid_challenge_no(self):
        # แก้ไข Test Case ตรงนี้เพื่อให้ได้ผลลัพธ์เป็น NO ครับ
        grid = ["zx", "ca"] 
        self.assertEqual(gridChallenge(grid), "NO")

    # --- Test Cases สำหรับ Two Characters ---
    def test_two_characters_valid(self):
        self.assertEqual(alternate("beabeefeab"), 5)

    def test_two_characters_invalid(self):
        self.assertEqual(alternate("ab"), 2)


# ==========================================================
# ส่วนนี้คือ STUB สำหรับเก็บคะแนนพิเศษ และเทสต์เพิ่มเติมเพื่อ Coverage 100%
# ==========================================================
class StubAPIClient:
    # สร้างคลาสปลอมขึ้นมาทำหน้าที่แทน ExternalAPI
    def __init__(self, stubbed_return_value):
        self.stubbed_return_value = stubbed_return_value

    def get_string_data(self):
        return self.stubbed_return_value

class TestStubBonus(unittest.TestCase):
    def test_service_with_stub(self):
        # เรากำหนดค่าคงที่ "acxz" ให้ Stub ปล่อยออกมา (แทนที่จะต่อ API จริง)
        stub_api = StubAPIClient("acxz")
        
        # เอา Stub ยัดเข้าไปใน Service
        service = HackerRankService(stub_api)
        
        # ทดสอบการทำงาน
        result = service.check_funny_string_from_api()
        
        # ค่าที่ได้ควรเป็น "Funny" เพราะ "acxz" เป็น Funny String
        self.assertEqual(result, "Funny")

    # --- เพิ่ม Test Case นี้เข้ามาเพื่อให้ครอบคลุมโค้ดบรรทัดที่ 6 ใน service.py ---
    def test_external_api_raises_error(self):
        api = ExternalAPI()
        # เช็คว่าถ้าเรียกใช้ API ของจริง จะต้องเกิด Error 'NotImplementedError'
        with self.assertRaises(NotImplementedError):
            api.get_string_data()

# --- เพิ่ม # pragma: no cover เพื่อบอกให้ Coverage ละเว้นบรรทัดนี้ไป ---
if __name__ == '__main__': # pragma: no cover
    unittest.main()