FREE_STANDARD_MINIMUM = 5000
STANDARD_FEE = 500
EXPRESS_FEE = 1200


def calculate_quote(price_cents, quantity, method):
    subtotal = price_cents * quantity

    if subtotal >= FREE_STANDARD_MINIMUM:
        shipping = 0
    elif method == "express":
        shipping = EXPRESS_FEE
    else:
        shipping = STANDARD_FEE

    return {
        "subtotal_cents": subtotal,
        "shipping_cents": shipping,
        "total_cents": subtotal + shipping,
    }
