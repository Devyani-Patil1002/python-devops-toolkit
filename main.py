
import argparse

# Create an argument parser to handle command-line inputs
parser = argparse.ArgumentParser(
    description="My First DevOps Python Tool"
)

# Accept folder path as a required command-line argument
parser.add_argument(
    "folder",
    help="Enter the folder path"
)

# Parse the command-line arguments provided by the user
args = parser.parse_args()

# Display the folder path entered by the user
print("Selected Folder:", args.folder)
