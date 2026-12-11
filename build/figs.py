"""Example figures for written content, computed from the same example set the site uses.
Every use in copy is labelled as an example."""
OZT, TOLA = 31.1034768, 11.6638
SPOT = 3565.50
SILVER = 41.20
PUR = {24: 1.0, 22: 0.9167, 21: 0.875, 18: 0.75, 14: 0.585, 10: 0.417, 9: 0.375}
FX = {"USD": 1, "EUR": 0.86, "GBP": 0.75, "AED": 3.6725, "SAR": 3.75, "QAR": 3.64, "KWD": 0.3055, "INR": 88.40, "PKR": 281.50,
      "BDT": 122.20, "CAD": 1.39, "AUD": 1.53, "SGD": 1.30, "MYR": 4.22, "EGP": 54.10, "NGN": 1375.0, "PHP": 64.20, "IDR": 18360.0, "LKR": 333.0}
SYM = {"USD": "$", "EUR": "€", "GBP": "£", "AED": "AED ", "SAR": "SAR ", "QAR": "QAR ", "KWD": "KWD ", "INR": "₹", "PKR": "Rs ",
       "BDT": "Tk ", "CAD": "C$", "AUD": "A$", "SGD": "S$", "MYR": "RM ", "EGP": "EGP ", "NGN": "₦", "PHP": "₱", "IDR": "Rp", "LKR": "Rs. "}


def g(k=24, cur="USD"):
    return SPOT / OZT * PUR[k] * FX[cur]


def money(v, cur="USD", dp=2):
    if cur == "KWD":
        dp = 3 if dp == 2 else dp
    s = f"{v:,.{dp}f}"
    return SYM[cur] + s


def melt(grams, k, cur="USD"):
    return grams * g(k, cur)
