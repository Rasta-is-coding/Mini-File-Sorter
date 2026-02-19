# 📂 Mini File Sorter
Do you have a messy desktop or cluttered directories? I definitely do!
So I wrote this simple Python script to automatically organize files based on their extensions.

It scans the directory where the script is located and moves files into folders named after their file extensions.

## 🧹  Let's arrange!
Place the script in the directory you want to organize and run it.
Your files will be sorted into extension-based folders.
By the way, It was super simple to make I just wanted to play around with Python's `os`  and `shutil` libraries a little bit.

### Example
Before:
```
project/
│
├── file1.txt
├── file2.xlsx
├── image.png
```

After:
```
project/
│
├── txt/
│   └── file1.txt
├── xlsx/
│   └── file2.xlsx
├── png/
│   └── image.png
```