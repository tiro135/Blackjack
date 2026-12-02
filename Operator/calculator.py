from RulePKG.Main_rule import score


def _reward(mine, other):
    if mine > 21 or mine < other:
        return -1
    elif mine > other:
        return 1
    else:
        return 0


def expected(hand, shown):
    cards = [(s, n) for s in range(2) for n in range(1, 14)]
    unseen = [card for card in cards if card not in hand + shown]

    hidden = []

    for card in unseen:
        total = score(shown + [card])
        first = score([shown[0], card])

        if total <= 21 and first != 21:
            hidden.append(card)

    if not hidden or len(unseen) < 2:
        raise ValueError("가능한 카드 조합이 없습니다.")

    mine = score(hand)
    hit = 0
    stand = 0

    for card in hidden:
        other = score(shown + [card])

        stand += _reward(mine, other)

        for draw in unseen:
            if draw != card:
                hit += _reward(score(hand + [draw]), other)

    count = len(hidden)

    return {
        "hit": hit / (count * (len(unseen) - 1)),
        "stand": stand / count
    }


def action(hand, shown):
    exp = expected(hand, shown)

    if exp["hit"] > exp["stand"]:
        return "hit"
    else:
        return "stand"