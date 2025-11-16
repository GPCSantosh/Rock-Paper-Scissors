# RPS.py

"""
Rock–Paper–Scissors bot.

Idea:
- Remember what the opponent has played so far.
- Look for repeated patterns in their last few moves.
- Use those patterns to guess their next move.
- Play the move that beats that guess.
"""

# How many previous moves we use as "context"
PATTERN_LENGTH = 4

# Global dictionary: key = pattern_of_5_moves (4 previous + 1 next), value = count
transition_counts = {}


def counter_move(move: str) -> str:
    """Return the move that wins against `move`."""
    beats = {"R": "P", "P": "S", "S": "R"}
    return beats[move]


def update_transition_model(history):
    """
    Update how often each 5-move sequence appears.

    We take the last PATTERN_LENGTH+1 moves from history
    and increase the count for that sequence.
    """
    if len(history) <= PATTERN_LENGTH:
        return

    # Example: if PATTERN_LENGTH = 4 and history ends with R P S R P
    # then pattern_key = "RPSRP"
    recent_five = "".join(history[-(PATTERN_LENGTH + 1):])
    transition_counts[recent_five] = transition_counts.get(recent_five, 0) + 1


def predict_next_move(history):
    """
    Predict the opponent's next move based on the last PATTERN_LENGTH moves.
    Falls back to simple frequency if we have no pattern data yet.
    """
    # Not enough moves yet: just assume they will repeat their most common move
    if len(history) <= PATTERN_LENGTH:
        counts = {m: history.count(m) for m in ("R", "P", "S")}
        return max(counts, key=counts.get)

    # The pattern we are currently in: last PATTERN_LENGTH moves
    recent_pattern = "".join(history[-PATTERN_LENGTH:])

    # For each possible next move, look up how often we have seen
    # (recent_pattern + that_move) in the past.
    candidate_scores = {}
    for possible_move in ("R", "P", "S"):
        key = recent_pattern + possible_move
        candidate_scores[possible_move] = transition_counts.get(key, 0)

    # If we have any non-zero scores, choose the most frequent continuation
    best_move = max(candidate_scores, key=candidate_scores.get)
    if candidate_scores[best_move] > 0:
        return best_move

    # Otherwise fall back to overall frequency of moves in history
    counts = {m: history.count(m) for m in ("R", "P", "S")}
    return max(counts, key=counts.get)


def player(prev_play, opponent_history=[]):
    """
    Main function called by the game engine.

    - `prev_play` is the opponent's last move ("R", "P", "S") or ""
      on the very first round.
    - We only get one argument when the engine calls us, so
      `opponent_history` is used as a persistent list to remember
      past opponent moves between calls.
    """

    # For the very first round, pretend the opponent played "R".
    if not prev_play:
        prev_play = "R"

    # Remember the opponent's last move
    opponent_history.append(prev_play)

    # First update our model with the new information
    update_transition_model(opponent_history)

    # Then use the model + history to guess their next move
    predicted = predict_next_move(opponent_history)

    # Finally, play the move that beats the prediction
    return counter_move(predicted)
