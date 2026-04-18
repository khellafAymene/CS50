from cs50 import get_float
from decimal import Decimal
while True:
    cash = get_float("change: ")
    if cash > 0:
        break

quarters = int(cash / 0.25)
cash = Decimal(str(cash))-Decimal(str(quarters*0.25))

dimes = int(float(cash) / 0.1)
cash = Decimal(str(cash))-Decimal(str(dimes*0.1))

nickels = int(float(cash) / 0.05)
cash = Decimal(str(cash))-Decimal(str(nickels*0.05))

pennies = int(float(cash) / 0.01)

print(quarters + dimes + nickels + pennies)
