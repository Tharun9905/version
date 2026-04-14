import sys
import os

FILE = "notes.txt"

def add_note(note):
    with open(FILE, "a") as f:
        f.write(note + "\n")
    print("Note added!")

def view_notes():
    if not os.path.exists(FILE):
        print("No notes found.")
        return
    
    with open(FILE, "r") as f:
        notes = f.readlines()
    
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note.strip()}")

def delete_note(index):
    if not os.path.exists(FILE):
        print("No notes found.")
        return
    
    with open(FILE, "r") as f:
        notes = f.readlines()
    
    if index <= 0 or index > len(notes):
        print("Invalid index")
        return
    
    notes.pop(index - 1)
    
    with open(FILE, "w") as f:
        f.writelines(notes)
    
    print("Note deleted!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: add/view/delete")
    
    cmd = sys.argv[1]
    
    if cmd == "add":
        add_note(" ".join(sys.argv[2:]))
    elif cmd == "view":
        view_notes()
    elif cmd == "delete":
        delete_note(int(sys.argv[2]))