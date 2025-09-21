# task1.py

def read_file_content(filename="sample.txt"):
    """
    Opens and reads a text file, printing its content line by line.
    Handles FileNotFoundError gracefully if the file does not exist.
    """
    try:
        print("Reading file content:")
        with open(filename, 'r') as file:
            line_number = 1
            for line in file:
                print(f"Line {line_number}: {line.strip()}") # .strip() removes leading/trailing whitespace, including newline characters
                line_number += 1
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

if _name_ == "_main_":
    # Create a dummy sample.txt for testing the success case
    try:
        with open("sample.txt", "w") as f:
            f.write("This is a sample text file.\n")
            f.write("It contains multiple lines.\n")
        read_file_content("sample.txt")
    except Exception as e:
        print(f"An error occurred while creating sample.txt: {e}")
    finally:
        # Clean up the dummy file
        import os
        if os.path.exists("sample.txt"):
            os.remove("sample.txt")
            
    print("\n--- Testing file not found case ---")
    read_file_content("non_existent_file.txt")