def read_sales_data(filepath):
    transactions = []
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            headers = file.readline().strip().split('|')

            for line in file:
                values = line.strip().split('|')
                transaction = dict(zip(headers, values))
                transaction['Quantity'] = int(transaction['Quantity'])
                transaction['UnitPrice'] = float(transaction['UnitPrice'])
                transactions.append(transaction)

        print(f"✓ Successfully read {len(transactions)} transactions")
        return transactions

    except Exception as e:
        print("❌ Error reading file:", e)
        return []
