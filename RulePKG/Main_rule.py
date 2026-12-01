def score(hand):
    nums = [min(n, 10) for _, n in hand]
    total = sum(nums)
    if 1 in nums and total + 10 <= 21:
        return total + 10
    return total

def blackjack(hand):
    return score(hand) == 21 and len(hand) == 2

def compare(a,b):
    def compare(a, b):
        if a > b:
            return "승리"
        elif a == b:
            return "무승부"
        else:
            return "패배"

def result(player, comuter):
    a,b = score(player.hand), score(comuter.hand)
    x,y = blackjack(player.hand), blackjack(comuter.hand)

    if x or y:
        return compare(x,y)

    if a > 21:
        return "패배"
    if b > 21:
        return "승리"
    if player.stop and comuter.stop:
        return compare(a,b)
    return None

    

    
