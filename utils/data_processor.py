from collections import defaultdict
from datetime import datetime


def calculate_total_revenue(transactions):
    return sum(t['Quantity'] * t['UnitPrice'] for t in transactions)


def validate_transactions(transactions):
    valid, invalid = [], []
    for t in transactions:
        if t['Quantity'] > 0 and t['UnitPrice'] > 0:
            valid.append(t)
        else:
            invalid.append(t)
    return valid, invalid


def region_wise_summary(transactions):
    region_data = defaultdict(lambda: {'sales': 0, 'count': 0})

    for t in transactions:
        amount = t['Quantity'] * t['UnitPrice']
        region_data[t['Region']]['sales'] += amount
        region_data[t['Region']]['count'] += 1

    return region_data


def daily_sales(transactions):
    daily = defaultdict(lambda: {'revenue': 0, 'count': 0, 'customers': set()})

    for t in transactions:
        date = t['Date']
        daily[date]['revenue'] += t['Quantity'] * t['UnitPrice']
        daily[date]['count'] += 1
        daily[date]['customers'].add(t['CustomerID'])

    return daily
