# This entrypoint file to be used in development. Start by reading README.md
from RPS_game import play, quincy, abbey, kris, mrugesh
from RPS import player
import test_module   # we’ll use this in step 3

if __name__ == "__main__":
    play(player, quincy, 1000)
    play(player, abbey, 1000)
    play(player, kris, 1000)
    play(player, mrugesh, 1000)

# Uncomment line below to play interactively against a bot:
# play(human, abbey, 20, verbose=True)

# Uncomment line below to play against a bot that plays randomly:
# play(human, random_player, 1000)



# Uncomment line below to run unit tests automatically
# main(module='test_module', exit=False)