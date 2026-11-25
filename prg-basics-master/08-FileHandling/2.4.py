###
# Saves to a file a list of employees working at a specified position.
#

# file names
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

# write selected employees to a file
with open('it_company.csv', 'r') as file:
   with open(position_file, 'w') as p_file:
      for line in file:
         if job_title in line:
            p_file.write(f'{line}')