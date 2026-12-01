import deco
from play import play
from Error import DeckError


def main():
    record = {"승리": 0, "패배": 0, "무승부": 0}
    first = 0

    while True:
        end, player, computer = play(record, first)
        record[end] += 1
        deco.show(player, computer, record, f"결과: {end}", reveal=True)

        again = input("다음 판을 시작할까요? (y/n) > ").strip().lower()
        while again not in ("y", "n"):
            again = input("y 또는 n을 입력하세요. > ").strip().lower()
        if again == "n":
            break
        first = 1 - first


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\n게임을 종료합니다.")
    except DeckError as error:
        print(error)