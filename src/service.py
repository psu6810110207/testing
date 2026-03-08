from src.algorithms import funnyString

class ExternalAPI:
    def get_string_data(self):
        # โค้ดส่วนนี้สมมติว่าต้องต่อเน็ตไปดึงข้อมูล ซึ่งเราไม่ต้องการรันจริงตอน Test
        raise NotImplementedError("Do not run this in tests!")

class HackerRankService:
    def __init__(self, api_client):
        self.api_client = api_client

    def check_funny_string_from_api(self):
        # ดึงข้อมูลจาก API แล้วส่งเข้าฟังก์ชัน funnyString
        data = self.api_client.get_string_data()
        return funnyString(data)