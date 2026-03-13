lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        lines.append(line)

with open('output.txt', 'w', encoding='utf-8') as output_file:
    for line in range(1, len(lines), 2):
        output_file.write(lines[line])
