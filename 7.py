lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        line = line.strip()
        if line != '100':
            lines.append(line)

with open('input.txt', 'w', encoding='utf-8') as output_file:
    output_file.write('\n'.join(lines))
