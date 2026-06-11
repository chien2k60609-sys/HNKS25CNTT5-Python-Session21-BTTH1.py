import logging
import os
import re
class InvalidAmountError(Exception):
    pass
class InsufficientBalanceError(Exception):
    pass
class Wallet:
    def __init__(self):
        self._balance = 0
    @property
    def balance(self):
        return self._balance
    def deposit(self, amount: int) -> int:
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )
        self._balance += amount
        return self._balance
    def transfer(self, phone: str, amount: int) -> int:
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )
        if amount > self._balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer {amount} VND "
                f"with balance {self._balance} VND."
            )
        self._balance -= amount
        return self._balance
class TransactionLogger:
    LOG_FILE = "momo_transactions.log"
    @classmethod
    def setup_logging(cls):
        logging.basicConfig(
            filename=cls.LOG_FILE,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            encoding="utf-8",
        )
    @classmethod
    def read_last_logs(cls, limit: int = 5):
        if not os.path.exists(cls.LOG_FILE):
            return None
        with open(cls.LOG_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
        return [line.strip() for line in lines[-limit:]]
def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("===============================================")
def validate_phone(phone: str) -> bool:
    return bool(re.match(r"^\d{10}$", phone))
def main():
    TransactionLogger.setup_logging()
    wallet = Wallet()
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                raw_amount = input("Nhập số tiền cần nạp: ").strip()
                amount = int(raw_amount)
                new_balance = wallet.deposit(amount)
                print(f"\nNạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {new_balance:,} VND")
                logging.info(
                    f"Deposit successful: +{amount} VND. "
                    f"Current Balance: {new_balance}"
                )
            except ValueError:
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for deposit.")
            except InvalidAmountError as e:
                print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: {str(e)}")
        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")
            phone = input("Nhập số điện thoại người nhận: ").strip()
            if not validate_phone(phone):
                print("\nLỗi: Số điện thoại phải đúng định dạng 10 số.")
                continue
            try:
                raw_amount = input("Nhập số tiền cần chuyển: ").strip()
                amount = int(raw_amount)
                if amount >= 10000000:
                    logging.warning(
                        f"High value transaction detected: "
                        f"{amount} VND to {phone}"
                    )
                new_balance = wallet.transfer(phone, amount)
                print(
                    f"\nChuyển tiền thành công tới số điện thoại {phone}."
                )
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {new_balance:,} VND")
                logging.info(
                    f"Transfer successful: -{amount} VND to {phone}. "
                    f"Current Balance: {new_balance}"
                )
            except ValueError:
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.error(
                    "ValueError: Invalid numeric input for transfer."
                )
            except (InvalidAmountError, InsufficientBalanceError) as e:
                if isinstance(e, InvalidAmountError):
                    print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
                    logging.error(f"InvalidAmountError: {str(e)}")
                else:
                    print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
                    print(f"Số dư hiện tại: {wallet.balance:,} VND")
                    logging.error(f"InsufficientBalanceError: {str(e)}")
        elif choice == "3":
            print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
            logs = TransactionLogger.read_last_logs()
            if not logs:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
            else:
                for idx, log in enumerate(logs, 1):
                    print(f"{idx}. {log}")
        elif choice == "4":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            print(f"Số dư hiện tại: {wallet.balance:,} VND")
            logging.info(
                f"Balance checked. Current Balance: {wallet.balance}"
            )
        elif choice == "5":
            print("Thoát chương ")
            logging.info("System shutdown")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
if __name__ == "__main__":
    main()