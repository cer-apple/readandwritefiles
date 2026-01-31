import csv

file = open('sales.csv', 'r')
reader = csv.reader(file)

next(reader)

totals = {}

#Calculation for total amount
for row in reader:
  customer_id = row[0]
  subtotal = float(row[3])
  tax = float(row[4])
  freight = float(row[5])

  total_amount = subtotal + tax + freight

  if customer_id in totals:
      totals[customer_id] += total_amount
  else:
      totals[customer_id] = total_amount

#Validation
#for customer_id, total in totals.items():
#    print(f'Customer ID: {customer_id} - Total Amount: ${total:,.2f}')

file.close()

outfile = open('salesreportFINAL.csv', 'w')
outfile.write('Customer ID,Total\n')

for customer_id, total in totals.items():
    outfile.write(f'{customer_id},{total:.2f}\n')

outfile.close()
