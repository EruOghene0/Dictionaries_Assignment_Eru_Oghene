


"""
Process the JSON file named school_data.json. Display only those schools 
that are part of the ACC, Big 12, Big Ten and SEC divisons.

Copy that info here:

"NCAA/NAIA conference number football (IC2020)","372","American Athletic Conference"
"NCAA/NAIA conference number football (IC2020)","108","Big Twelve Conference"
"NCAA/NAIA conference number football (IC2020)","107","Big Ten Conference"
"NCAA/NAIA conference number football (IC2020)","130","Southeastern Conference"


Display report for all universities that have a graduation rate for Women over 75%
Display report for all universities that have a total price for in-state students living off campus over $60,000



"""

import json

infile = open('school_data.json', 'r')

schools = json.load(infile)

infile.close()

print('\n')

conference_schools = [372, 108, 107, 130]

#all universities

print('=' * 25, 'GRADUATION RATE', '=' * 25, '\n')

for school in schools:
    if school['NCAA']["NAIA conference number football (IC2020)"] in conference_schools:
        grad_rate = school['Graduation rate  women (DRVGR2020)']

        if grad_rate is not None:
            if grad_rate > 75:
                print(f"University: {school['instnm']}")
                print(f"Graduation Rate for Women: {grad_rate}%")
                print()

print('\n')

print('=' * 25, 'STUDENTS LIVING OFF-CAMPUS', '=' * 25, '\n')

for school in schools:
    if school['NCAA']["NAIA conference number football (IC2020)"] in conference_schools:
        price = school['Total price for in-state students living off campus (not with family)  2020-21 (DRVIC2020)']

        if price is not None:
            if price > 60000:
                print(f"University: {school['instnm']}")
                print(f"Total price for in-state students living off campus: ${price:,.2f}")
                print()


print()