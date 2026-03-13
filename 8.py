import random

JANUARY_DAYS = 31
FEBRUARY_DAYS = 28
MARCH_DAYS = 31
APRIL_DAYS = 30
MAY_DAYS = 31
JUNE_DAYS = 30
JULY_DAYS = 31
AUGUST_DAYS = 31
SEPTEMBER_DAYS = 30
OCTOBER_DAYS = 31
NOVEMBER_DAYS = 30
DECEMBER_DAYS = 31

JANUARY_END = JANUARY_DAYS
FEBRUARY_END = JANUARY_END + FEBRUARY_DAYS
MARCH_END = FEBRUARY_END + MARCH_DAYS
APRIL_END = MARCH_END + APRIL_DAYS
MAY_END = APRIL_END + MAY_DAYS
JUNE_END = MAY_END + JUNE_DAYS
JULY_END = JUNE_END + JULY_DAYS
AUGUST_END = JULY_END + AUGUST_DAYS
SEPTEMBER_END = AUGUST_END + SEPTEMBER_DAYS
OCTOBER_END = SEPTEMBER_END + OCTOBER_DAYS
NOVEMBER_END = OCTOBER_END + NOVEMBER_DAYS
DECEMBER_END = NOVEMBER_END + DECEMBER_DAYS

days = []

with open('input.txt', 'w', encoding='utf-8') as generate_file:
    for line in range(1, 366):
        number = random.randint(0, 5000)
        generate_file.write(str(number) + '\n')

with open('input.txt', 'r', encoding='utf-8') as output_file:
    for line in output_file:
        line = line.strip()
        days.append(int(line))

avg_january = sum(days[0:JANUARY_END]) // JANUARY_DAYS
avg_february = sum(days[JANUARY_END:FEBRUARY_END]) // FEBRUARY_DAYS
avg_march = sum(days[FEBRUARY_END:MARCH_END]) // MARCH_DAYS
avg_april = sum(days[MARCH_END:APRIL_END]) // APRIL_DAYS
avg_may = sum(days[APRIL_END:MAY_END]) // MAY_DAYS
avg_june = sum(days[MAY_END:JUNE_END]) // JUNE_DAYS
avg_july = sum(days[JUNE_END:JULY_END]) // JULY_DAYS
avg_august = sum(days[JULY_END:AUGUST_END]) // AUGUST_DAYS
avg_september = sum(days[AUGUST_END:SEPTEMBER_END]) // SEPTEMBER_DAYS
avg_october = sum(days[SEPTEMBER_END:OCTOBER_END]) // OCTOBER_DAYS
avg_november = sum(days[OCTOBER_END:NOVEMBER_END]) // NOVEMBER_DAYS
avg_december = sum(days[NOVEMBER_END:DECEMBER_END]) // DECEMBER_DAYS

with open('output.txt', 'w', encoding='utf-8') as output_file:
    output_file.write(str(avg_january) + '\n')
    output_file.write(str(avg_february) + '\n')
    output_file.write(str(avg_march) + '\n')
    output_file.write(str(avg_april) + '\n')
    output_file.write(str(avg_may) + '\n')
    output_file.write(str(avg_june) + '\n')
    output_file.write(str(avg_july) + '\n')
    output_file.write(str(avg_august) + '\n')
    output_file.write(str(avg_september) + '\n')
    output_file.write(str(avg_october) + '\n')
    output_file.write(str(avg_november) + '\n')
    output_file.write(str(avg_december) + '\n')
