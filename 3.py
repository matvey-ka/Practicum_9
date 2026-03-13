lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        lines.append(line[0])

with open('output.txt', 'w', encoding='utf-8') as output_file:
    output_file.write(''.join(lines))
