import os

directory = r'C:\Users\dhiaguetiti\Desktop\projet stage\PFA\cheque\val\images'

files = os.listdir(directory)

image_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.txt','webp'))]

image_files.sort()

for idx, file in enumerate(image_files, start=1):
    new_name = f"Img{idx:02d}{os.path.splitext(file)[1]}"
    
    current_path = os.path.join(directory, file)
    new_path = os.path.join(directory, new_name)
    
    os.rename(current_path, new_path)

    print(f"Renamed {file} to {new_name}")