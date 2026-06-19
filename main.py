# Champion (ABC - lớp trừu tượng)
#    ├── Warrior (Chiến binh)
#    └── Mage (Pháp sư)



from abc import ABC, abstractmethod

class Champion(ABC):
    """
    Lớp trừu tượng Champion: khuôn mẫu cho mọi quân cờ.
    """
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Phương thức trừu tượng: mỗi hệ tướng tự định nghĩa cách tính sát thương kỹ năng."""
        pass

    def get_combat_power(self):
        """Tính điểm chiến lực: HP + (Skill Damage * 1.5)."""
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng chiến lực."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        else:
            raise TypeError("Không thể cộng Champion với kiểu dữ liệu này.")

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh chiến lực."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        else:
            raise TypeError("So sánh chỉ áp dụng giữa các Champion.")


class Warrior(Champion):
    """Lớp Warrior: Chiến binh, có giáp cộng thêm."""
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """Lớp Mage: Pháp sư, có hệ số phép thuật."""
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


# ------------------ QUẢN LÝ BỂ TƯỚNG ------------------
champion_pool = {
    "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
}

def show_champion_pool():
    print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print("Mã     | Tên tướng            | Hệ       | HP    | ATK   | Chỉ số riêng      | Chiến lực")
    print("-"*100)
    for champ in champion_pool.values():
        if isinstance(champ, Warrior):
            print(f"{champ.champion_id:<6} | {champ.name:<18} | Warrior  | {champ.base_hp:<5} | {champ.base_atk:<5} | Armor: {champ.shield_bonus:<10} | {int(champ.get_combat_power())}")
        elif isinstance(champ, Mage):
            print(f"{champ.champion_id:<6} | {champ.name:<18} | Mage     | {champ.base_hp:<5} | {champ.base_atk:<5} | Mana: {champ.ability_power:<10} | {int(champ.get_combat_power())}")
    print("-"*100)


def add_champion():
    system_choice = input("Chọn hệ (1 - Warrior, 2 - Mage): ")
    champ_id = input("Nhập mã tướng: ")
    if champ_id in champion_pool:
        print("Mã tướng đã tồn tại, không thể thêm!")
        return
    name = input("Nhập tên tướng: ")
    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
    except ValueError:
        print("Sai định dạng số, hủy thao tác.")
        return

    if system_choice == "1":
        try:
            armor = int(input("Nhập Armor: "))
        except ValueError:
            print("Sai định dạng số, hủy thao tác.")
            return
        champ = Warrior(champ_id, name, hp, atk, armor)
    elif system_choice == "2":
        try:
            mana = float(input("Nhập Mana: "))
        except ValueError:
            print("Sai định dạng số, hủy thao tác.")
            return
        champ = Mage(champ_id, name, hp, atk, mana)
    else:
        print("Lựa chọn hệ không hợp lệ.")
        return

    champion_pool[champ_id] = champ
    print(f"Thêm tướng {champ.__class__.__name__} thành công!")
    print(f"Mã: {champ.champion_id} | Tên: {champ.name} | Chiến lực: {int(champ.get_combat_power())}")


def compare_champions():
    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")
    champ1 = champion_pool.get(id1)
    champ2 = champion_pool.get(id2)
    if not champ1:
        print(f"Mã tướng {id1} không hợp lệ, bỏ qua!")
        return
    if not champ2:
        print(f"Mã tướng {id2} không hợp lệ, bỏ qua!")
        return
    print("Thông tin so sánh:")
    print(f"{id1} - {champ1.name} | Hệ: {champ1.__class__.__name__} | Chiến lực: {int(champ1.get_combat_power())}")
    print(f"{id2} - {champ2.name} | Hệ: {champ2.__class__.__name__} | Chiến lực: {int(champ2.get_combat_power())}")
    if champ1 > champ2:
        print(f"Kết quả: {id1} - {champ1.name} mạnh hơn {id2} - {champ2.name}.")
    else:
        print(f"Kết quả: {id2} - {champ2.name} mạnh hơn hoặc bằng {id1} - {champ1.name}.")


def team_power():
    ids = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").split(",")
    total_power = 0
    print("Danh sách đội hình:")
    for i, champ_id in enumerate(ids, 1):
        champ_id = champ_id.strip()
        champ = champion_pool.get(champ_id)
        if champ:
            print(f"{i}. {champ_id} - {champ.name} | Chiến lực: {int(champ.get_combat_power())}")
            total_power = champ + total_power
        else:
            print(f"Mã tướng {champ_id} không hợp lệ, bỏ qua!")
    print(f"Tổng chiến lực đội hình: {int(total_power)}")


def main():
    while True:
        print("\n--- MENU ---")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            show_champion_pool()
        elif choice == "2":
            add_champion()
        elif choice == "3":
            compare_champions()
        elif choice == "4":
            team_power()
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại.")

if __name__ == "__main__":
    main()
