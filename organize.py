import os 
import shutil

folder_path = r"C:\Users\ADMIN\Downloads"

for filename in os.listdir(folder_path): 
    old_file_location = os.path.join(folder_path, filename)
    if os.path.isfile(old_file_location):
        file_parts = filename.split(".")
        if len(file_parts)>1:
            extension = file_parts[-1].lower()
            
            new_subfolder = os.path.join(folder_path, extension) 
            if not os.path.exists(new_subfolder):
                os.makedirs(new_subfolder)
                
        new_file_location = os.path.join(new_subfolder, filename)
        shutil.copy(old_file_location, new_file_location)