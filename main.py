
import argparse

# Create argument parser
parser = argparse.ArgumentParser(
    description="My First DevOps Python Tool"
)

# Accept folder path from user
parser.add_argument(
    "folder",
    help="Enter the folder path"
)

# Read the input
args = parser.parse_args()

# Display the folder path
print("Selected Folder:", args.folder)
