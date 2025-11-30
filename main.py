import tkinter
from gui import build_ui
from db import init_db

def app():
    init_db()
    root = tkinter.Tk()
    root.title('Egészség kalkulátor')
    build_ui(root)
    root.mainloop()

if __name__ == '__main__':
    app()