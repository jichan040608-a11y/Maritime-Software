# 2-08 항해 - 선박 제원 관리와 검색 프로그램

ships = [
    {"name": "HANNAH", "type": "LPG선", "tonnage": 25000, "year": 2018},
    {"name": "OCEAN STAR", "type": "유조선", "tonnage": 50000, "year": 2020},
    {"name": "BLUE SEA", "type": "컨테이너선", "tonnage": 30000, "year": 2019},
    {"name": "KOREA GAS", "type": "LPG선", "tonnage": 40000, "year": 2022},
    {"name": "PACIFIC", "type": "벌크선", "tonnage": 60000, "year": 2017},
]


def print_ships(data):
    if not data:
        print("\n검색 결과가 없습니다.")
        return
    print("\n" + "-" * 78)
    print(f"{'번호':<6}{'선박명':<22}{'선종':<18}{'총톤수(GT)':>16}{'건조연도':>12}")
    print("-" * 78)
    for idx, ship in enumerate(data, start=1):
        print(f"{idx:<6}{ship['name']:<22}{ship['type']:<18}{ship['tonnage']:>16,}{ship['year']:>12}")
    print("-" * 78)


def add_ship():
    print("\n[선박 정보 등록]")
    name = input("선박명: ").strip()
    if not name:
        print("선박명은 비워둘 수 없습니다.")
        return
    if any(s["name"].casefold() == name.casefold() for s in ships):
        print("이미 등록된 선박명입니다.")
        return

    ship_type = input("선종: ").strip()
    if not ship_type:
        print("선종은 비워둘 수 없습니다.")
        return

    try:
        tonnage = int(input("총톤수(GT): ").replace(",", "").strip())
        year = int(input("건조연도: ").strip())
    except ValueError:
        print("총톤수와 건조연도는 숫자로 입력해야 합니다.")
        return

    if tonnage <= 0:
        print("총톤수는 0보다 커야 합니다.")
        return
    if not 1800 <= year <= 2100:
        print("건조연도를 확인해 주세요. (1800~2100)")
        return

    ships.append({"name": name, "type": ship_type, "tonnage": tonnage, "year": year})
    print(f"'{name}' 선박 정보가 등록되었습니다.")


def search_ship():
    print("\n[선박 검색]")
    print("1. 선박명으로 검색")
    print("2. 선종으로 검색")
    choice = input("검색 조건 선택: ").strip()
    keyword = input("검색어: ").strip().casefold()
    if not keyword:
        print("검색어를 입력해 주세요.")
        return

    if choice == "1":
        results = [s for s in ships if keyword in s["name"].casefold()]
    elif choice == "2":
        results = [s for s in ships if keyword in s["type"].casefold()]
    else:
        print("1 또는 2를 선택해 주세요.")
        return

    print_ships(results)
    print(f"검색 결과: {len(results)}척")


def count_by_type():
    print("\n[선종별 선박 개수]")
    counts = {}
    for ship in ships:
        kind = ship["type"]
        counts[kind] = counts.get(kind, 0) + 1
    for kind in sorted(counts):
        print(f"{kind}: {counts[kind]}척")
    print(f"전체 등록 선박: {len(ships)}척")


def main():
    while True:
        print("\n========== 선박 제원 관리 시스템 ==========")
        print("1. 선박 정보 등록")
        print("2. 전체 선박 조회")
        print("3. 선박 조건 검색")
        print("4. 선종별 개수 집계")
        print("5. 프로그램 종료")
        print("==========================================")
        choice = input("메뉴를 선택하세요: ").strip()

        if choice == "1":
            add_ship()
        elif choice == "2":
            print_ships(ships)
            print(f"전체 등록 선박: {len(ships)}척")
        elif choice == "3":
            search_ship()
        elif choice == "4":
            count_by_type()
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 메뉴입니다. 1~5 사이의 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()
