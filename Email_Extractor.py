import re
import os

# Pattern to find email addresses
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

def extract_email(input_file, output_file):

    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Input file '{input_file}' not found.")
        return

    # Read file content
    with open(input_file, "r") as file:
        content = file.read()

    # Find all email addresses
    found = re.findall(pattern, content)

    # Remove duplicates and convert to lowercase
    unique_emails = []

    for email in found:
        email = email.lower()

        if email not in unique_emails:
            unique_emails.append(email)

    # Sort emails alphabetically
    unique_emails.sort()

    # Save emails to output file
    with open(output_file, "w") as file:
        for email in unique_emails:
            file.write(email + "\n")

    # Display result
    print(f"Found {len(unique_emails)} unique email address(es).")
    print(f"Saved to '{output_file}'.")


if __name__ == "__main__":

    input_path = input("Enter path to source .txt file: ").strip()

    output_path = input(
        "Enter path for output file (default: extracted_emails.txt): "
    ).strip()

    if output_path == "":
        output_path = "extracted_emails.txt"

    extract_email(input_path, output_path)