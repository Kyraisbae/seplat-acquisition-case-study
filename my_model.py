production = 145000
number_of_days = 92
oil_price = 104
key_number = 0.66
barrels = production * number_of_days / 1_000_000  # million barrels equivalent
revenue = barrels * oil_price * key_number
print("Predicted Q4 revenue (US$ millions) :", revenue)