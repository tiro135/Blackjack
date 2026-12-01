from RulePKG.Main_rule import score


def cards(hand, hidden=False):
    pictures = []
    for i, (s, n) in enumerate(hand):
        rank = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(n, str(n))
        face = f"{rank:<3} {('S', 'H')[s]:>3}"
        if hidden and i == 0:
            face = "   ?   "
        pictures.append(["+-------+", f"|{face}|", "|       |", "+-------+"])
    return "\n".join(" ".join(p[i] for p in pictures) for i in range(4))


def show(player, computer, record, message="", reveal=False):
    print("\n" * 20)
    print("========== BLACKJACK ==========")
    print(f"누적: {record['승리']}승 {record['패배']}패 | 무효 {record['무효']}판")
    total = str(score(computer.hand)) if reveal else "?"
    state = "멈춤" if computer.stop else "진행"
    print(f"\n컴퓨터 | 합계 {total} | {state}")
    print(cards(computer.hand, hidden=not reveal))
    state = "멈춤" if player.stop else "진행"
    print(f"\n플레이어 | 합계 {score(player.hand)} | {state}")
    print(cards(player.hand))
    print(f"\n{message}")