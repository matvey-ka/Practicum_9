lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        lines.append(line)

with open('output.txt', 'w', encoding='utf-8') as output_file:
    try:
        if int(lines[0]) == len(lines) - 1:
            output_file.write('YES')
        else:
            output_file.write('NO')
    except ValueError:
        output_file.write('ERROR')
