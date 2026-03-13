lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        if line[0] == 'A' or line[0] == 'a':
            lines.append(line)

with open('output.txt', 'w', encoding='utf-8') as output_file:
    output_file.write(''.join(lines))
