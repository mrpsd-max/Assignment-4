# task2.py

def write_and_append_to_file(filename="output.txt"):
    """
    Takes user input, writes it to a file, appends additional data,
    and then reads and displays the final content of the file.
    """
    # 1. Take user input and write it to the file
    user_initial_input = input("Enter text to write to the file: ")
    try:
        with open(filename, 'w') as file: # 'w' mode overwrites the file if it exists, creates if not
            file.write(user_initial_input + "\n") # Add a newline for better readability
        print(f"Data successfully written to {filename}.")
    except IOError as e:
        print(f"Error writing to file: {e}")
        return

    # 2. Append additional data to the same file
    user_additional_input = input("Enter additional text to append: ")
    try:
        with open(filename, 'a') as file: # 'a' mode appends to the file
            file.write(user_additional_input + "\n") # Add a newline
        print("Data successfully appended.")
    except IOError as e:
        print(f"Error appending to file: {e}")
        return

    # 3. Read and display the final content of the file
    print(f"\nFinal content of {filename}:")
    try:
        with open(filename, 'r') as file:
            for line in file:
                print(line.strip()) # .strip() removes trailing newline characters
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found after operations.")
    except IOError as e:
        print(f"Error reading file: {e}")

if _name_ == "_main_":
    write_and_append_to_file("output.txt")
    # Clean up the output.txt file after running for demonstration purposes
    import os
    if os.path.exists("output.txt"):
        os.remove("output.txt")