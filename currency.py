import sqlite3

#each currency conversion rate to AUD
rate_to_aud = {'VND': 0.000055, 'AUD': 1.0, 'USD': 1.44, 'EUR': 1.62, 'GBP': 1.9}

supported_currencies = list(rate_to_aud.keys())

def convert_amount(amount, from_curr, to_curr):
    from_curr = from_curr.upper().strip()
    to_curr = to_curr.upper().strip()

    if from_curr not in supported_currencies:
        raise ValueError(f"Unsupported source currency. Supported currencies are: {', '.join(supported_currencies)}")
    
    if to_curr not in supported_currencies:
        raise ValueError(f"Unsupported target currency. Supported currencies are: {', '.join(supported_currencies)}")
    
    amount_in_aud = amount * rate_to_aud[from_curr]
    converted_amount = amount_in_aud / rate_to_aud[to_curr]
    
    return converted_amount


