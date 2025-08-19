def modify_content(content):
    """
    Modify the content of the file.
    For example, convert all text to uppercase.
    You can customize this function as needed.
    """
    return content.upper()

def process_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as infile:
            original_content = infile.read()
            print("✅ File read successfully!")

        modified_content = modify_content(original_content)

        new_filename = "modified_" + filename
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
            print(f"📝 Modified content written to '{new_filename}'")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except IOError:
        print("❌ Error: Unable to read or write the file. Check permissions or file status.")

# Run the program
process_file()
