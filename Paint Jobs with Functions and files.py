#Jallys Sosa
#Prof. Chloe Gerhardson
#Paint Job with Functions and Output Files
# 11/29/2025

#Input

def main():

##Wall Space in sqft
    fWallSpace = 0

    #fWallSpace = float(input("Enter wall space in square feet:  "))

    while fWallSpace <= 0:
        try:
            fWallSpace = float(input("Enter wall space in square feet:  "))
            if fWallSpace <= 0:
                print ("Input must be a positive numeric value")
        except ValueError:
                print ("Input must be a numeric value")

## Price of Paint
    fPaintPrice = 0

    while fPaintPrice <= 0:
            try:
                fPaintPrice = float (input("Enter paint price per gallon:  "))
                if fPaintPrice <= 0:
                    print ("Input must be a positive numeric value")
            except ValueError:
                        print ("Input must be a numeric value")

## ft price per gallon
    fPaintGallons= 0

    while fPaintGallons <=0:
        try:
            fPaintGallons = int(input("Enter feet price per gallon:  "))
            if fPaintGallons <= 0:
                print ("Input must be a positive numeric value")
        except ValueError:
                    print ("Input must be a numeric value")

##Hours per gallon
    fHours = 0

    while fHours <=0:
        try:
            fHours = float(input("How many hours per gallon:  "))
            if fHours <=0:
                print ("Input must be a positive numeric value")
        except ValueError:
            print ("Input must be a numeric value")

## Cost of Labor per hour
    fPaintCost = 0

    while fPaintCost <=0:
        try:
            fPaintCost = float(input("Labor charge per hour:  "))
            if fPaintCost <=0:
                print ("Input must be a positive numeric value")
        except ValueError:
            print ("Input must be a numeric value")

##State Tax

            fTaxRate=sTax
        
    sTax = str(input("State job is in (enter abbreviation):  "))

    if sTax== "CT" or sTax=="ct": fTaxRate = 0.6
    if sTax=="MA" or sTax=="ma": fTaxRate = 0.625
    if sTax== "ME" or sTax=="me": fTaxRate= .085
    if sTax=="NH" or sTax=="nh": fTaxRate = .0
    if sTax=="RI" or sTax=="ri": fTaxRate= .07
    if sTax== "VT" or sTax=="vt": fTaxRate= .06
    else: fTaxRate = 0.

    ##Last names

    sLastName = str(input("Customer Last Name:  "))

    
    ## Gallons of paint

    fTotal=(fWallSpace/fPaintGallons)
    fLaborHours=(fPaintGallons * (fWallSpace/fPaintGallons))
    fLaborCost=(fHours*fPaintCost)
    fLaborCharges=((fPaintCost/fHours)*fWallSpace)
    fPriorTax=(fTotal+fLaborHours+fLaborCost+fLaborCharges/fTaxRate)

    fTotalCost=fTotal+fLaborHours+fLaborCost+fLaborCharges+fPriorTax

#print("Gallons of paint:  " +format (fTotal, ",.2f"))

    #fPaintPrice = getFloatInput("Enter Paint Price")
    #iPaintGallons = getGallonsOfPaint
    #fHours = getLabourHours
    #fPaintCost = getPaintCost
    #fTax = getSalesTax
    

main()
