import deco
from init import Card, Player
from Error import ActionError
from Operator.calculator import action
from RulePKG.Main_rule import result

import deco
from init import Card, Player
from Error import ActionError
from Operator.calculator import action
from RulePKG.Main_rule import result


def play(record, first=0):
    cards = Card()
    player, computer = Player(cards), Player(cards)
    people = [player, computer]
    turn = first
    message = "두 장으로 시작합니다. 첫 카드는 상대에게 숨깁니다."

    while True:
        end = result(player, computer)
        if end is not None:
            return end, player, computer

        current = people[turn]
        if current.stop:
            turn = 1 - turn
            continue

        deco.show(player, computer, record, message)
        if turn == 0:
            key = input("1: 카드 받기 / 2: 멈추기 > ").strip()
            choice = {"1": "hit", "2": "stand"}.get(key, "")
        else:
            choice = action(computer.hand, player.hand[1:])

        try:
            current.act(choice, cards)
        except ActionError as error:
            message = str(error)
            continue

        name = ("플레이어", "컴퓨터")[turn]
        text = {"hit": "카드 받기", "stand": "멈추기"}[choice]
        message = f"{name}: {text}"
        turn = 1 - turn