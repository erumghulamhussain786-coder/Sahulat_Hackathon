import pandas as pd
from clean_data import clean_amount, clean_method, load_data


def to_list(series):
    """Turn a result into a plain list, with None for missing values."""
    return [None if pd.isna(x) else x for x in series]


results = []   # (name, type, expected, actual, pass?)

# Test 1 - NORMAL: text amounts with PKR and commas
actual = to_list(clean_amount(pd.Series(["3510 PKR", "2,500", "1000"])))
expected = [3510, 2500, 1000]
results.append(("T1 amounts", "Normal", expected, actual, actual == expected))

# Test 2 - INVALID: words, negative number, empty text
actual = to_list(clean_amount(pd.Series(["abc", "-500", ""])))
expected = [None, None, None]
results.append(("T2 amounts", "Invalid", expected, actual, actual == expected))

# Test 3 - EDGE: spelling variants, extra spaces, capital letters
actual = to_list(clean_method(pd.Series([" jazz cash ", "JAZZCASH", "Easypaisa"])))
expected = ["JazzCash", "JazzCash", "Easypaisa"]
results.append(("T3 methods", "Edge", expected, actual, actual == expected))

# Test 4 (bonus) - ERROR HANDLING: file that does not exist
actual = load_data("data/not_a_real_file.csv")
expected = None
results.append(("T4 missing file", "Invalid", expected, actual, actual is expected))

print("\nTEST RESULTS")
print("-" * 70)
for name, kind, exp, act, ok in results:
    print(name, "|", kind)
    print("  Expected:", exp)
    print("  Actual:  ", act)
    print("  Result:  ", "PASS" if ok else "FAIL")
print("-" * 70)