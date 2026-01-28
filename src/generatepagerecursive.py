import os
from generatepage import generate_page

def generate_page_recursively(dir_path_content, template_path, dest_dir_path, basepath="/"):
    items = os.listdir(dir_path_content)
    for item in items:
        from_path = os.path.join(dir_path_content, item)
        dest_path = os.path.join(dest_dir_path, item)
    
        if os.path.isfile(from_path):
            if item.endswith('.md'):
                dest_path = dest_path.replace('.md', '.html')
                generate_page(from_path, template_path, dest_path, basepath)
        else:
            generate_page_recursively(from_path, template_path, dest_path, basepath)