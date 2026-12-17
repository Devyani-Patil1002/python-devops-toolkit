
import subprocess
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s'
)

logging.info("DevOps script started")

try:
    # Run Linux command using Python
    result = subprocess.run(
        ["pwd"],
        capture_output=True,
        text=True,
        check=True
    )

    print("Current Directory:", result.stdout.strip())

    logging.info("Command executed successfully")

except subprocess.CalledProcessError as e:
    logging.error(f"Command failed: {e}")

logging.info("DevOps script completed")
