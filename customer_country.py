import csv

customers = open('customers.csv', 'r')
csv_file = csv.reader(customers, delimiter=',')

outfile = open('customer_country.csv', 'w')
outfile.write('Full Name,Country\n')

next(csv_file)

count = 0

for row in csv_file:
  name = row[1] + '  ' + row[2]
  country = row[4]

  outfile.write(name + ',' + country + '\n')
  count += 1

outfile.close()

print('Total number of customers read:', count)