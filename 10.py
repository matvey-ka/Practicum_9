def date_to_day(date):
    day, month = map(int, date.split('.'))
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return sum(days_in_month[:month]) + day


lines = []

with open('input.txt', 'r', encoding='utf-8') as input_file:
    for line in input_file:
        lines.append(line)

current_date = lines[0].strip()
current_day = date_to_day(current_date)
cells = int(lines[1].strip())

result = []

for i in range(2, 2 + cells):
    parts = lines[i].strip().split()
    cell_number = parts[0]
    storage_date = parts[1]
    storage_day = date_to_day(storage_date)

    if current_day - storage_day > 3:
        result.append(cell_number)

with open('output.txt', 'w', encoding='utf-8') as output_file:
    for cell in result:
        output_file.write(cell + '\n')
