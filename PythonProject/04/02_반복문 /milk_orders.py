milk_orders = {'101': {'milk':1, 'yogurt': 5},
               '102': {'milk':2},
               '103': {'milk': 1, 'yogurt': 10},
               '104': {'yogurt': 15}}

for i in milk_orders:
    if milk_orders[str(i)].get('milk'):
        print("%s 호 milk : %s" % (i, milk_orders[str(i)]['milk']))