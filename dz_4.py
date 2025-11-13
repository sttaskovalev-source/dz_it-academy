#decorator
def apply_discount(func):
    def inner(prices,vip=False):
        if vip == True:
            return func(prices,vip)/100*80
        else:
            return func(prices,vip)
    return inner




@apply_discount
def total_price(prices, vip =   False):
    return sum(prices)


print(total_price([100, 200, 300]))  # 600
print(total_price([100, 200, 300], vip=True)) # 480