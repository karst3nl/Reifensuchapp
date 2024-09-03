import csv



name=["karst3nl"]

with open ("data.csv", mode="w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(name)

