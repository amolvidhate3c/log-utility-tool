# Log Utility Tool - Reads a log file and counts errors and warnings

def analyze_logs(file_path):
    error_count = 0
    warning_count = 0
    
    print("--- Reading Log File ---")
    try:
        with open(file_path, 'r') as file:
            for line in file:
                if "ERROR" in line:
                    error_count += 1
                elif "WARNING" in line:
                    warning_count += 1
                    
        print(f"Total Warnings Found: {warning_count}")
        print(f"Total Errors Found: {error_count}")
        print("------------------------")
        
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")

if __name__ == "__main__":
    analyze_logs("sample.log")
