from tkinter import *
from tkinter import filedialog, messagebox
import csv
class FileManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Text and CSV File Manager')
        self.file_path = None

