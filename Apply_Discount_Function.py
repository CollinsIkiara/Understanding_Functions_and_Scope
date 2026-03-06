# The function below is a simple implementation functions using one that calculates the final price of something after applying a discount. The function takes the original price and the discount percentage as arguments and returns the final price.

def apply_discount(price, discount):
    """
    Calculate the final price after applying a discount.

    Parameters:
    price (int/float): The original price of the item.
    discount (int/float): The discount percentage to apply.

    Returns:
    float: The final price after applying the discount.
    """
    if not isinstance(price, (int, float)):
        return ('The price should be a number')
    elif not isinstance(discount, (int, float)):
        return ('The discount should be a number')
    elif discount < 0 or discount > 100:
        return ('The discount should be between 0 and 100')
    else:
        discount = price * (discount / 100)
        price = price - discount
        print(price)
    
# Example usage:

apply_discount(100, 20)  # This will return 80.0, as the final price after applying a 20% discount on $100 is $80.
apply_discount(200, 50)   # This will return 100.0, as the final price after applying a 50% discount on $200 is $100.
apply_discount(50, 0)     # This will return 50.0, as the final price after applying a 0% discount on $50 is still $50.
apply_discount(100, 100) # This will return 0.0, as the final price after applying a 100% discount on $100 is $0.
apply_discount(74.5, 20.0) # This will return 59.6, as the final price after applying a 20% discount on $74.5 is $59.6.