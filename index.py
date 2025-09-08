import os 
import shutil


# Big dictionary from above
file_extensions = {
    'pdf': 'Documents', 'doc': 'Documents', 'docx': 'Documents', 'txt': 'Documents', 'rtf': 'Documents',
    'odt': 'Documents', 'ppt': 'Documents', 'pptx': 'Documents', 'xls': 'Documents', 'xlsx': 'Documents',
    'csv': 'Documents', 'jpg': 'Images', 'jpeg': 'Images', 'png': 'Images', 'gif': 'Images', 'bmp': 'Images',
    'tiff': 'Images', 'svg': 'Images', 'webp': 'Images', 'mp3': 'Audio', 'wav': 'Audio', 'flac': 'Audio',
    'aac': 'Audio', 'ogg': 'Audio', 'm4a': 'Audio', 'mp4': 'Videos', 'mkv': 'Videos', 'avi': 'Videos',
    'mov': 'Videos', 'wmv': 'Videos', 'flv': 'Videos', 'webm': 'Videos', 'zip': 'Archives', 'rar': 'Archives',
    '7z': 'Archives', 'tar': 'Archives', 'gz': 'Archives', 'py': 'Code', 'js': 'Code', 'html': 'Code',
    'css': 'Code', 'java': 'Code', 'c': 'Code', 'cpp': 'Code', 'cs': 'Code', 'php': 'Code', 'rb': 'Code',
    'exe': 'Executables', 'msi': 'Executables', 'bat': 'Executables', 'sh': 'Executables', 'iso': 'Disk Images',
    'dmg': 'Disk Images'
}
# paste the path that you want to organize
path = input ("Enter path: ")

for file in os.listdir(path):
    # loops thru all the files in this dir
    full_path = os.path.join(path, file)

    #check if may existing folder, if yes then ignore
    if os.path.isdir(full_path):
        continue
    
    # get the file extension then remove the dot (.) so from .txt -> txt and making sure na naka lower()
    _, ext = os.path.splitext(file)
    ext = ext.lower().lstrip('.')

    # Skip files with no extension
    if not ext:
        continue

    # creating a folder based sa value from the dictionary
    # if no matching value from the dictionary just make a folder based from the file extension
    folder_name = file_extensions.get(ext,ext.upper())

    # Create folder path
    folder_path = os.path.join(path, folder_name)
    os.makedirs(folder_path, exist_ok=True)

    
    # Moves the file into its new folder.
    shutil.move(full_path, os.path.join(folder_path, file))

print("Files organized!")