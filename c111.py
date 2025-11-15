def totalcalc(bill,tip_perc):
    tip=(tip_perc/100)*bill
    totalbill=tip+bill
    totalbill=round(totalbill,2)
    print("you will pay", totalbill)

totalcalc(300,20)