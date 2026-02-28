import math

class Board:
    def __init__(self):
        # Initializing the board with 4 seeds in each of the 12 pits
        self.board = [4, 4, 4, 4, 4, 4, 0, 4, 4, 4, 4, 4, 4, 0]
    
    def print_board(self):
        print("Player 2's pits:", self.board[7:13])
        print("Player 1's pits:", self.board[0:6])
        print("Player 1's store:", self.board[6])
        print("Player 2's store:", self.board[13])

    def make_move(self, move, player):
        new_board = self.board[:]
        seeds = new_board[move]
        new_board[move] = 0
        index = move

        while seeds > 0:
            index = (index + 1) % 14
            if (player == 1 and index != 13) or (player == 2 and index != 6):
                new_board[index] += 1
                seeds -= 1
        # Return a new Board object, not just the list
        new_board_instance = Board()
        new_board_instance.board = new_board
        return new_board_instance

    def valid_moves(self, player):
        valid_moves = []
        if player == 1:
            valid_moves = [i for i in range(6) if self.board[i] > 0]
        elif player == 2:
            valid_moves = [i + 7 for i in range(6) if self.board[i + 7] > 0]
        return valid_moves

    def game_over(self):
        # Check if all pits of either player are empty
        return sum(self.board[0:6]) == 0 or sum(self.board[7:13]) == 0

    def evaluate(self):
        return self.board[6] - self.board[13]  # Player 1's store - Player 2's store


class Game:
    def __init__(self):
        self.board = Board()
        self.current_player = 1

    def switch_turn(self):
        self.current_player = 3 - self.current_player

    def minimax(self, depth, is_maximizing_player):
        if depth == 0 or self.board.game_over():
            return self.board.evaluate()

        if is_maximizing_player:
            best_value = -math.inf
            for move in self.board.valid_moves(2):
                new_board = self.board.make_move(move, 2)
                value = self.minimax(depth - 1, False)
                best_value = max(best_value, value)
            return best_value
        else:
            best_value = math.inf
            for move in self.board.valid_moves(1):
                new_board = self.board.make_move(move, 1)
                value = self.minimax(depth - 1, True)
                best_value = min(best_value, value)
            return best_value

    def run_game(self):
        while not self.board.game_over():
            self.board.print_board()

            if self.current_player == 1:
                # Human Player
                move = int(input(f"Player {self.current_player}, make your move (0-5): "))
                if move in self.board.valid_moves(self.current_player):
                    self.board = self.board.make_move(move, self.current_player)
                    self.switch_turn()
                else:
                    print("Invalid move. Try again.")
            else:
                # AI Player (Using Minimax Algorithm)
                best_move = None
                best_value = -math.inf
                for move in self.board.valid_moves(self.current_player):
                    new_board = self.board.make_move(move, self.current_player)
                    value = self.minimax(3, False)
                    if value > best_value:
                        best_value = value
                        best_move = move
                print(f"AI Player makes move: {best_move}")
                self.board = self.board.make_move(best_move, self.current_player)
                self.switch_turn()

        self.board.print_board()
        print(f"Game Over! Player {self.current_player} wins!")


# Main Function
def main():
    game = Game()
    game.run_game()


if __name__ == "__main__":
    main()



