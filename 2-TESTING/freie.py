
import csv
def main():
    #1. This code snippet asks the user for a username and deletes the user's record from file.
    lagerplatz="2"
    test= "testtttt"

    with open("frei.csv", "r",newline="") as datafile:
        
        data = csv.DictReader(datafile)
        originaldata = list(data)
        datalist = [str(row["lagerplatz"]) for row in originaldata]


    print(datalist)
    datalist.remove(lagerplatz)
    
    print(datalist)

    updatefile(datalist)







def updatefile(datalist):
    with open("frei.csv","w",newline="") as f:
        header = ["lagerplatz"]
        Writer=csv.writer(f,)
        Writer.writeheader()
        Writer.writerows(datalist)
        print("File has been updated")






main()