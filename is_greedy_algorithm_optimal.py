def greedy_coin_change(currency_system, amount):
    coins = sorted(currency_system, reverse=True)
    count = 0
    for coin in coins:
        if amount == 0:
            break
        if coin <= amount:
            num_coins = amount // coin
            count += num_coins
            amount -= num_coins * coin
    if amount != 0:
        return -1
    return count

def is_greedy_algorithm_optimal(currency_system, n):
    currency_system.sort()
    is_optimal = True
    if len(currency_system) >= 1:
        if currency_system[0] != 1:
            return False
        elif currency_system[0] == 1:
            if is_greedy_algorithm_optimal(currency_system[:(n-1)], n-1):
                for i in range(n-1):
                    denomination = currency_system[i]
                    new_currency_system = currency_system[:i] + currency_system[(i+1):]
                    if not is_optimal:
                        break
                    for x in range(denomination * currency_system[i + 1] + 1):
                        if x*denomination < currency_system[i + 1]:
                            continue
                        if x*denomination % currency_system[i + 1] == 0:
                            is_optimal = True
                            break
                        if greedy_coin_change(new_currency_system, x*denomination) > x or greedy_coin_change(new_currency_system, x*denomination) == -1:
                            is_optimal = False
                            break
                if is_optimal:
                    return True
                elif not is_optimal:
                    return False
            else:
                return False
    else:
        return True
    
currency_system_example = [1, 6, 17]
if is_greedy_algorithm_optimal(currency_system_example, len(currency_system_example)):
    print("Greedy algorithm is always optimal!")
else:
    print("Greedy algorithm is not always optimal!")