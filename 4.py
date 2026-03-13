lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        line = line.strip()
        if len(line) > 20:
            lines.append(line)

with open('output.txt', 'w', encoding='utf-8') as output_file:
    output_file.write('\n'.join(lines))
