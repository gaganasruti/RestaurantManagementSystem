import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mainwindow import MainWindow
from ctypes import windll
windll.shcore.SetProcessDpiAwareness(1)

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
