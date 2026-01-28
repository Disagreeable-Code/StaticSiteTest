import os
import shutil
import sys

from copystatic import copy_files_recursive
from generatepage import generate_page
from generatepagerecursive import generate_page_recursively

dir_path_static = "./static"
dir_path_public = "./public"
dir_path_index = "./content/index.md"
dir_path_template = "./template.html" 
dir_path_indexhtml = "./public/index.html"
dir_path_content = "./content"
dir_path_dox = "./docs"


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    print(f"Building site with basepath: {basepath}")
    
    print("Deleting public directory...")
    if os.path.exists(dir_path_dox):
        shutil.rmtree(dir_path_dox)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_dox)

    generate_page(dir_path_index, dir_path_template, dir_path_indexhtml, basepath="/")

    generate_page_recursively(dir_path_content, dir_path_template, dir_path_dox, basepath="/")
    

main()
