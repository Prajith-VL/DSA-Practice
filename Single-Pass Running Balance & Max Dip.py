#DSA — Arrays: Single-Pass Running Balance & Max Dip

def running_balance_and_max_dip(transactions):
    final_balance = 0
    lowest_balance_reached = 0

    for n in transactions :
        final_balance += n
        if final_balance < lowest_balance_reached:
            lowest_balance_reached = final_balance
        

    return (final_balance, lowest_balance_reached)

print (running_balance_and_max_dip([100, -150, 20, -40, 200]))

