class TextEditor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def add_text(self, new_text):
        self.undo_stack.append(self.text)
        if self.text:  # if text already exists
            self.text += " " + new_text
        else:          # first word
            self.text += new_text
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.text)
            self.text = self.undo_stack.pop()
        else:
            print("⚠ Nothing to undo")

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.text)
            self.text = self.redo_stack.pop()
        else:
            print("⚠ Nothing to redo")

    def show(self):
        print(f"\n📝 Current Text: {self.text}\n")


# -------- Runtime Interface --------

editor = TextEditor()

print("=== Mini Text Editor (Undo/Redo using Two Stacks) ===")
print("Commands:")
print(" add    -> Add text")
print(" undo   -> Undo last action")
print(" redo   -> Redo last undone action")
print(" show   -> Show current text")
print(" exit   -> Exit program")

while True:
    command = input("\nEnter command: ").lower()

    if command == "add":
        text = input("Enter text to add: ")
        editor.add_text(text)

    elif command == "undo":
        editor.undo()

    elif command == "redo":
        editor.redo()

    elif command == "show":
        editor.show()

    elif command == "exit":
        print("Exiting editor...")
        break

    else:
        print("Invalid command. Try again.")