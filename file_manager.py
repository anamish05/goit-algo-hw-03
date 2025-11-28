import os
import shutil


def parse(src_path, dest_path):
    
    try:
        items=os.listdir(src_path)    # list all files in source directory
    except Exception as e:
        print(f"Error accessing {src_path}: {e}")

    for item in items:
        path=os.path.join(src_path, item)    # for each file create a path to it

        if os.path.isdir(path):       # Recursive call if file is a directory
            parse(path, dest_path)
        else:                         # else if file is file, manage it
            ext= os.path.splitext(item)[1].lstrip(".").lower()   # get file extension
            if not ext:
                ext="no_extension"   # if no extension, use name "no_extension"
            
            ext_dir=os.path.join(dest_path, ext)
            os.makedirs(ext_dir, exist_ok=True)   # create a directory for the extension type if doesn't exist

            try:
                shutil.copy(path, os.path.join(ext_dir, item))
            except Exception as e:
                print(f"Error copying {path}: {e}")
    
    print("File copying and sorting complete.")
    

def main():
    directory=input("Enter the source directory path: ")
    destination=input("Enter the destination directory path: ")
    if os.path.isdir(directory) and os.path.isdir(destination):
        parse(directory, destination)
    else:
        print("Invalid directory path(s). Please try again.")
    

if __name__ == "__main__":
    main()

    