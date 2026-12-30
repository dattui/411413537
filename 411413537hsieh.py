import math
import random
from datetime import datetime


class SmartParkingLot:

  def __init__(self, hourly_rate=50, capacity=20):
    # 在場車輛：{車牌: 進場時間}
    self.parking_lot = {}
    # 歷史出場紀錄：儲存每筆結算明細，方便 demo 展示營收與紀錄
    self.history = []
    self.hourly_rate = hourly_rate
    self.capacity = capacity

  def _generate_plate(self):
    """隨機產生模擬車牌（例如 ABC-1234），並避免直接撞上目前在場車輛"""
    while True:
      letters = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=3))
      numbers = "".join(random.choices("0123456789", k=4))
      plate = f"{letters}-{numbers}"
      if plate not in self.parking_lot:
        return plate

  def vehicle_entry(self, plate=None):
    """模擬車輛進場與 Webcam 辨識"""
    # 車位滿載防呆
    if len(self.parking_lot) >= self.capacity:
      print("❌ 【系統提示】停車場已滿載，暫停車輛進場！\n")
      return

    # 若未傳入車牌，改由 Webcam 模擬隨機產生
    if not plate:
      plate = self._generate_plate()
    else:
      plate = plate.strip().upper()

    # 阻擋重複入場
    if plate in self.parking_lot:
      print(f"❌ 【系統提示】車牌 {plate} 已經在停車場內，無法重複進場！\n")
      return

    entry_time = datetime.now()
    self.parking_lot[plate] = entry_time

    print("\n🚗 ［Webcam 觸發：車輛進場］")
    print(f"   • 車牌號碼: {plate}")
    print(f"   • 進場時間: {entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   • 剩餘車位: {self.capacity - len(self.parking_lot)}/{self.capacity}")
    print("   • 柵門狀態: 開啟 🟢 (歡迎光臨！)\n")

  def vehicle_exit(self, plate):
    """模擬車輛出場、計算時間與費用"""
    plate = plate.strip().upper()

    # 阻擋不在場車牌出場
    if plate not in self.parking_lot:
      print(f"❌ 【系統提示】找不到車牌 {plate} 的進場紀錄，請確認車號！\n")
      return

    exit_time = datetime.now()
    entry_time = self.parking_lot.pop(plate)

    # 計算停放時間與無條件進位計費時數
    duration = exit_time - entry_time
    total_seconds = max(0, duration.total_seconds())
    total_hours = total_seconds / 3600
    billed_hours = max(1, math.ceil(total_hours))
    fee = billed_hours * self.hourly_rate

    # 寫入歷史紀錄
    self.history.append({
        "plate": plate,
        "entry_time": entry_time,
        "exit_time": exit_time,
        "billed_hours": billed_hours,
        "fee": fee,
    })

    print("\n🚙 ［Webcam 觸發：車輛出場］")
    print(f"   • 車牌號碼: {plate}")
    print(f"   • 進場時間: {entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   • 出場時間: {exit_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   • 停車時數: {total_hours:.2f} 小時（計費時數: {billed_hours} 小時）")
    print(f"   • 應繳費用: {fee} 元")
    print("   • 柵門狀態: 開啟 🟢 (一路平安！)\n")

  def show_status(self):
    """查看目前停車場狀況與累計營收"""
    total_revenue = sum(record["fee"] for record in self.history)
    print(
        f"\n📊 【目前停車場車輛統計】 (在場: {len(self.parking_lot)}/{self.capacity} | 累計營收: {total_revenue} 元)"
    )
    if not self.parking_lot:
      print("   目前停車場內無車輛。")
    else:
      print(f"   {'車牌號碼':<12} | {'進場時間'}")
      print("-" * 35)
      for plate, entry_time in self.parking_lot.items():
        print(f"   {plate:<12} | {entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 35)


# --- 互動選單主程式 ---
if __name__ == "__main__":
  my_parking = SmartParkingLot(hourly_rate=60, capacity=20)

  while True:
    print("=== 智慧停車場管理系統模擬 ===")
    print("1. 模擬車輛進場 (Webcam 自動隨機產生車牌)")
    print("2. 模擬車輛進場 (手動輸入車牌)")
    print("3. 模擬車輛出場 (輸入車牌計算費用)")
    print("4. 查看目前停車場內的車輛與營收")
    print("5. 離開系統")

    choice = input("請選擇操作項目 (1-5): ").strip()

    if choice == "1":
      my_parking.vehicle_entry()
    elif choice == "2":
      plate_input = input("請輸入車牌號碼 (例如 ABC-1234): ").strip()
      if plate_input:
        my_parking.vehicle_entry(plate_input)
      else:
        print("❌ 輸入不能為空！\n")
    elif choice == "3":
      plate_input = input("請輸入準備離場的車牌號碼: ").strip()
      if plate_input:
        my_parking.vehicle_exit(plate_input)
      else:
        print("❌ 輸入不能為空！\n")
    elif choice == "4":
      my_parking.show_status()
    elif choice == "5":
      print("感謝使用智慧停車場管理系統，程式已結束。")
      break
    else:
      print("❌ 選項錯誤，請重新輸入 1~5 的數字。\n")
