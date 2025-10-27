import random


def _beats(move):
    return {'R': 'P', 'P': 'S', 'S': 'R'}[move]


def player(prev_play, opponent_history=[], my_history=[],

           my_play_order=[{
               "RR": 0, "RP": 0, "RS": 0,
               "PR": 0, "PP": 0, "PS": 0,
               "SR": 0, "SP": 0, "SS": 0,
           }]
           ):
    if prev_play:
        opponent_history.append(prev_play)

    if len(my_history) >= 2:
        last_two_my_moves = "".join(my_history[-2:])
        my_play_order[0][last_two_my_moves] += 1

    if not opponent_history:
        move = random.choice(['R', 'P', 'S'])
        my_history.append(move)
        return move

    my_last_move = my_history[-1]

    potential_my_plays = [
        my_last_move + "R",
        my_last_move + "P",
        my_last_move + "S",
    ]
    sub_order = {
        k: my_play_order[0][k]
        for k in potential_my_plays
    }

    predicted_my_move = max(sub_order, key=sub_order.get)[-1:]

    predicted_abbey_move = _beats(predicted_my_move)

    abbey_beater_move = _beats(predicted_abbey_move)

    ngram_pred = None
    if len(opponent_history) >= 2:
        trans2 = {}
        for i in range(len(opponent_history) - 2):
            key = (opponent_history[i], opponent_history[i + 1])
            nxt = opponent_history[i + 2]
            trans2.setdefault(key, {'R': 0, 'P': 0, 'S': 0})
            trans2[key][nxt] += 1

        key = (opponent_history[-2], opponent_history[-1])
        if key in trans2:
            total_obs = sum(trans2[key].values())
            if total_obs >= 5:
                ngram_pred = max(trans2[key], key=trans2[key].get)

    cycle_pred = None
    H = opponent_history
    n = len(H)
    if n >= 5:
        for k in (2, 3, 5):
            if n - k <= 0:
                continue
            cycle = H[-k:]
            matches = sum(1 for i in range(n - k) if H[i] == cycle[i % k])
            if matches / (n - k) > 0.65:
                cycle_pred = cycle[n % k]
                break

    last_10 = my_history[-10:]
    freq = {'R': 0, 'P': 0, 'S': 0}
    for m in last_10:
        freq[m] += 1
    least_played = min(freq, key=freq.get)

    if ngram_pred:
        move = _beats(ngram_pred)
    elif cycle_pred:
        if random.random() < 0.08:
            move = least_played
        else:
            move = _beats(cycle_pred)
    elif abbey_beater_move:
        move = abbey_beater_move
    else:
        move = least_played

    my_history.append(move)
    return move