scores = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

def min_pts(limit):
    return lambda pts: pts >= limit

# Recursive function
def check_limits(limits):
    if not limits:  # Warunek stopu (pusta lista progów)
        return
    current_limit = limits[0]
    passed = list(filter(min_pts(current_limit), scores)) #Funkcja filter() otrzymuje jako pierwszy argument stworzoną przed chwilą funkcję lambda, a jako drugi — listę wyników scores
    print(f'Min {current_limit} pts: {passed}')
    check_limits(limits[1:])  # Wywołanie rekurencyjne dla pozostałych progów

check_limits([70, 40, 30])
