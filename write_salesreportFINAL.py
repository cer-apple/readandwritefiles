import csv
outfile = open('salesreportFINAL.csv', 'w', newline='')
writer = csv.writer(outfile)

writer.writerow(["Customer ID", "Total"])

outfile.close()

print("created salesreportFINAL.csv")