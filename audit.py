import os
import json
import argparse

def audit_directory(output_file, min_size):
    directory = os.getcwd()
    file_list = []
    
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            if size >= min_size:
                file_info = {
                    "name": filename,
                    "size_bytes": size
                }
                file_list.append(file_info)
    
    output = json.dumps(file_list, indent=4)
    print(output)
    with open(output_file, "w") as f:
        f.write(output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audit directory files.")
    parser.add_argument("--output", default="report.json", help="Output JSON file path.")
    parser.add_argument("--min-size", type=int, default=0, help="Minimum file size in bytes.")
    args = parser.parse_args()
    
    audit_directory(args.output, args.min_size)
