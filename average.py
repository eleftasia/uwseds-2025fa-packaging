def arithmetic_mean(vals):
    sum_vals = 0
    for val in vals:
        sum_vals += val
    return sum_vals/len(vals)


def geometric_mean(vals):
    prod = 1
    for val in vals:
        prod *= val
    return prod**(1/len(vals))


def median(vals):
    vals = sorted(vals)
    if len(vals) % 2 != 0:
        return vals[round(len(vals)/2) - 1]
    lower = vals[int(len(vals)/2) - 1]
    upper = vals[int(len(vals)/2)]
    return (lower + upper)/2
