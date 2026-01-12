#!/usr/bin/python3
import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Minesweeper:
    def __init__(self, width=10, height=10, mines=10):
        self.width = width
        self.height = height

        total_cells = width * height
        if mines < 0 or mines > total_cells:
            raise ValueError(f"mines must be between 0 and {total_cells}")

        self.mines = set(random.sample(range(total_cells), mines))
        self.revealed = [[False for _ in range(width)] for _ in range(height)]

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def print_board(self, reveal=False):
        clear_screen()
        print('  ' + ' '.join(str(i) for i in range(self.width)))
        for y in range(self.height):
            print(y, end=' ')
            for x in range(self.width):
                if reveal or self.revealed[y][x]:
                    if (y * self.width + x) in self.mines:
                        print('*', end=' ')
                    else:
                        count = self.count_mines_nearby(x, y)
                        print(count if count > 0 else ' ', end=' ')
                else:
                    print('.', end=' ')
            print()

    def count_mines_nearby(self, x, y):
        count = 0
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue  # ne pas compter la case elle-même
                nx, ny = x + dx, y + dy
                if self.in_bounds(nx, ny) and (ny * self.width + nx) in self.mines:
                    count += 1
        return count

    def reveal(self, x, y):
        if not self.in_bounds(x, y):
            return True  # on ignore juste l’action (pas game over)

        if self.revealed[y][x]:
            return True  # déjà révélé

        if (y * self.width + x) in self.mines:
            return False  # mine -> perdu

        self.revealed[y][x] = True

        if self.count_mines_nearby(x, y) == 0:
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    if self.in_bounds(nx, ny) and not self.revealed[ny][nx]:
                        self.reveal(nx, ny)

        return True

    def has_won(self):
        # gagné si toutes les cases non-minées sont révélées
        for y in range(self.height):
            for x in range(self.width):
                is_mine = (y * self.width + x) in self.mines
                if not is_mine and not self.revealed[y][x]:
                    return False
        return True

    def play(self):
        while True:
            self.print_board()

            try:
                x = int(input("Enter x coordinate: "))
                y = int(input("Enter y coordinate: "))
            except ValueError:
                input("Invalid input. Press Enter...")
                continue

            if not self.reveal(x, y):
                self.print_board(reveal=True)
                print("Game Over! You hit a mine.")
                break

            if self.has_won():
                self.print_board(reveal=True)
                print("GG! You cleared the board!")
                break

if __name__ == "__main__":
    game = Minesweeper()
    game.play()
