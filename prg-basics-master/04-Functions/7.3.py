#samlpe result
#Enter month number: 9
#The name of month 9 is September

import months_module
month_number = int(input('Enter month number: '))

month_name = months_module.month(month_number)

print(f'The name of month {month_number} is {month_name}')