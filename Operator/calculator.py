from RulePKG.Main_rule import score

def _reward(mine, other):
    if mine > 21 or mine < other:
        return -1
    if mine > other:
        return 1
    return 0

def expected(hand,shown):
    if not shown:
        raise ValueError('상대방의 초기 공개 카드가 필요합니다.')

    cards = [(s, n) for s in range(2) for n in range(1, 14)]
    unseen = [card for card in cards if card not in hand + shown]
    hidden = [card for card in unseen if score(shown + [card]) <= 21 and score(shown[0], card) != 21]

    if not hidden or len(unseen) == 0:
        raise ValueError('공개 정보에 맞는 카드 조합이 없습니다.')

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
    return {'hit': hit/(count * (len(unseen)-1)), 'stand': stand/count}

def action(hand, shown):
    exp = expected(hand, shown)
    if exp['hit'] > exp['stand']:
        return 'hit'
    else:
        return 'stand'