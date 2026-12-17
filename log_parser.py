def parse_logs(file_path):

    info_count = 0
    warning_count = 0
    error_count = 0

    with open(file_path, "r") as file:

        for line in file:

            if "INFO" in line:
                info_count += 1

            elif "WARNING" in line:
                warning_count += 1

            elif "ERROR" in line:
                error_count += 1

    print("Log Summary")
    print("INFO:", info_count)
    print("WARNING:", warning_count)
    print("ERROR:", error_count)


if __name__ == "__main__":
    parse_logs("sample.log")
