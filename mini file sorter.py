import os
import shutil

def sort() -> None :
    path = os.path.dirname(os.path.abspath(__file__))
    for file_name in os.listdir(path):

        # See if the file is folder
        if not os.path.isfile(os.path.join(path, file_name)):
            continue

        # Ignore the sorter script itself
        if file_name == "sorter.py":
            continue

        extension = file_name.split('.')[-1]
        name, ext = os.path.splitext(file_name)

        folder_path = os.path.join(path, extension)
        os.makedirs(folder_path, exist_ok=True)

        try:
            shutil.move(os.path.join(path,file_name),os.path.join(path,extension))

        except shutil.Error:
            print(f"File '{file_name}' already exists.")
            number = 1

            while os.path.exists(os.path.join(os.path.join(path ,extension),f"{name}({number}){ext}")):
                number +=1

            print(f"File has renamed to '{name}({number}){ext}'.")
            
            # Rename the existing file and move it
            shutil.move(os.path.join(path, file_name),os.path.join(os.path.join(path,extension) , f"{name}({number}){ext}"))
            
sort()