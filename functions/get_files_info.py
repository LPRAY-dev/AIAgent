import os

def get_files_info(working_directory, directory="."):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'
        
        item_list = []
        
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            
            if os.path.isfile(item_path):
                item_list.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
            if os.path.isdir(item_path):
                item_list.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
        
        final_list = "\n".join(item_list)

        return final_list
    
    except Exception as e:
        return f"Error: {e}"