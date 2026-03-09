def read_all_lines(file_path):
    with open(file_path, 'r') as file:

        for line in file:
            print(line.strip())