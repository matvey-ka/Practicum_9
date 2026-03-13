lines = []
data_error = False

with open ('input.txt', 'r', encoding='utf-8') as input_file:
    try:
        for line in input_file:
            line = line.strip()
            lines.append(int(line))
    except ValueError:
        data_error = True

with open('output.txt', 'w', encoding='utf-8') as output_file:
    if data_error or len(lines) < 3:
        output_file.write('data error')
    else:
        try:
            output_file.write(str(lines[0] / lines[1] + lines[2]))
        except ZeroDivisionError:
            output_file.write('division by zero')
