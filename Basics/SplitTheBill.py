##
# Program that helps split the bill
#
# @author: Mark Lou
# @course: ICS3UC
# @date: 25/2/25
##

#Inputs
Bill = float(input("Enter total bill: "))
People = int(input("People at the table: "))
TipPercentage = float(input("Percentage to tip: "))
TaxPercentage = float(input("Percentage to tax: "))

#Calculations
Tip = Bill * (TipPercentage / 100)
Tax = Bill * (TaxPercentage / 100)
Subtotal = Bill + Tax + Tip
PersonPays = Subtotal / People

#Output
print("Tax will be:      $" + str(round(Tax, 2)))
print("Tip will be:      $" + str(round(Tip, 2)))
print("Subtotal:         $" + str(round(Subtotal, 2)))
print("Each person pays: $" + str(round(PersonPays, 2)))