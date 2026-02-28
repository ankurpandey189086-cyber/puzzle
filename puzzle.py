import tkinter as tk
import random

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Puzzle Game")

        self.symbols = ['🍎','🍌','🍇','🍓','🍍','🥝','🍒','🍉']
        self.cards = []
        self.buttons = []
        self.flipped = []
        self.matched_pairs = 0
        self.time_left = 60
        self.timer_id = None

        self.create_widgets()
        self.start_game()

    def create_widgets(self):
        self.timer_label = tk.Label(self.root, text="Time Left: 60", font=("Arial", 16))
        self.timer_label.grid(row=0, column=0, columnspan=4, pady=10)

        self.restart_button = tk.Button(self.root, text="Restart", command=self.start_game)
        self.restart_button.grid(row=1, column=0, columnspan=4, pady=5)

        self.frame = tk.Frame(self.root)
        self.frame.grid(row=2, column=0, columnspan=4)

    def start_game(self):
        # Reset variables
        self.cards = self.symbols * 2
        random.shuffle(self.cards)
        self.flipped = []
        self.matched_pairs = 0
        self.time_left = 60

        # Clear old buttons
        for widget in self.frame.winfo_children():
            widget.destroy()

        self.buttons = []

        # Create card buttons
        for i in range(16):
            btn = tk.Button(self.frame, text="?", font=("Arial", 20), width=4, height=2,
                            command=lambda i=i: self.flip_card(i))
            btn.grid(row=i//4, column=i%4, padx=5, pady=5)
            self.buttons.append(btn)

        # Start timer
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.update_timer()

    def update_timer(self):
        self.timer_label.config(text=f"Time Left: {self.time_left}")

        if self.time_left > 0:
            self.time_left -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            self.disable_all()
            tk.messagebox.showinfo("Game Over", "⏰ Time's up!")

    def flip_card(self, index):
        if len(self.flipped) == 2 or self.buttons[index]["text"] != "?":
            return

        self.buttons[index]["text"] = self.cards[index]
        self.flipped.append(index)

        if len(self.flipped) == 2:
            self.root.after(700, self.check_match)

    def check_match(self):
        i1, i2 = self.flipped

        if self.cards[i1] == self.cards[i2]:
            self.buttons[i1]["state"] = "disabled"
            self.buttons[i2]["state"] = "disabled"
            self.matched_pairs += 1

            if self.matched_pairs == len(self.symbols):
                if self.timer_id:
                    self.root.after_cancel(self.timer_id)
                tk.messagebox.showinfo("Congratulations", "🎉 You Win!")

        else:
            self.buttons[i1]["text"] = "?"
            self.buttons[i2]["text"] = "?"

        self.flipped = []

    def disable_all(self):
        for btn in self.buttons:
            btn["state"] = "disabled"


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x500")
    game = MemoryGame(root)
    root.mainloop()