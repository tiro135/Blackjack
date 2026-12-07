def score(hand):
    nums = []
    for card in hand:
        n = card[1]
        if n > 10:
            nums.append(10)
        else:
            nums.append(n)
            
    total = sum(nums)

    if 1 in nums and total + 10 <= 21:
        total += 10
    return total

def blackjack(hand):
    return score(hand) == 21 and len(hand) == 2

def compare(a,b):
        if a > b:
            return "승리"
        elif a == b:
            return "무승부"
        else:
            return "패배"

def result(player, computer):
    a = score(player.hand)
    b = score(computer.hand)

    x = blackjack(player.hand)
    y = blackjack(computer.hand)

    if x or y:
        return compare(x,y)

    if a > 21:
        return "패배"
    if b > 21:
        return "승리"
    if player.stop and computer.stop:
        return compare(a,b)
    return None

    

    
