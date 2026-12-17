import subprocess

def check_server():

    server = "google.com"

    result = subprocess.run(
        ["ping", "-c", "4", server],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Server is UP")
    else:
        print("Server is DOWN")


if __name__ == "__main__":
    check_server()
