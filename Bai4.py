import logging

# Cấu hình Logging
logging.basicConfig(
    filename='tournament_app.log',
    filemode='a',
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    logging.info("Coach viewed the team roster.")
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    for player in roster_list:
        try:
            p_id = player.get("player_id", "Unknown")
            name = player.get("name", "Unknown")
            role = player.get("role", "Unknown")
            salary = player.get("salary", 0.0)
            status = player.get("status", "Unknown")

            display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
            print(
                f"{p_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f}      | {status}")
        except KeyError as e:
            print("Lỗi: Dữ liệu tuyển thủ không hợp lệ.")
            logging.error(f"KeyError in display_roster: {e}")


def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if any(p["player_id"] == player_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(
            f"Failed to sign player - Duplicate player ID {player_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)

            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary:.1f}")


def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    target_player = None
    for player in roster_list:
        if player["player_id"] == player_id:
            target_player = player
            break

    if not target_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player.get('name')}")
    print(f"Vị trí: {target_player.get('role')}")
    print(f"Lương hiện tại: {target_player.get('salary'):,.1f}")
    print(f"Trạng thái hiện tại: {target_player.get('status')}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("\nLương phải là số dương. Vui lòng nhập lại.")
                    continue
                old_salary = player["salary"]
                player["salary"] = new_salary
                print(
                    f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}")
                logging.info(
                    f"Updated player {player_id} salary from {old_salary:.1f} to {new_salary:.1f}")
                break
            except ValueError:
                print("\nLương phải là số. Vui lòng nhập lại.")
    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        while True:
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            if status_choice == "1":
                new_status = "Active"
                break
            elif status_choice == "2":
                new_status = "Benched"
                break
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")

        old_status = target_player["status"]
        target_player["status"] = new_status
        print(
            f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(
            f"Updated player {player_id} status from {old_status} to {new_status}")
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")


def calculate_actual_pay(player):
    if "salary" not in player or "status" not in player:
        raise KeyError("Missing key 'salary' or 'status' in player data.")

    base_salary = float(player["salary"])
    status = str(player["status"]).strip().capitalize()

    if status == "Benched":
        return base_salary * 0.5
    return base_salary


def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("\nĐội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)

    total_payroll = 0.0
    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)

            p_id = player["player_id"]
            name = player["name"]
            status = player["status"]
            base_salary = player["salary"]

            print(
                f"{p_id:<8} | {name:<15} | {status:<10} | {base_salary:,<12.1f} | {actual_pay:,.1f}")
            total_payroll += actual_pay

        print("-" * 80)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(
            f"Generated monthly payroll report. Total: {total_payroll:.1f}")

    except KeyError as e:
        print("\nLỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(
            f"Missing key while generating payroll report: '{str(e)}'")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            logging.info("System shutting down.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5!")
            logging.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()
