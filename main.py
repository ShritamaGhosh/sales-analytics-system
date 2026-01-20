from utils.file_handler import read_sales_data
from utils.data_processor import (
    calculate_total_revenue,
    validate_transactions,
    region_wise_summary,
    daily_sales
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)
from datetime import datetime


def generate_sales_report(transactions, enriched, output_file='output/sales_report.txt'):
    total_revenue = calculate_total_revenue(transactions)
    dates = sorted(t['Date'] for t in transactions)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("="*50 + "\n")
        f.write("SALES ANALYTICS REPORT\n")
        f.write(f"Generated: {datetime.now()}\n")
        f.write(f"Records Processed: {len(transactions)}\n")
        f.write("="*50 + "\n\n")

        f.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
        f.write(f"Date Range: {dates[0]} to {dates[-1]}\n\n")

        region_data = region_wise_summary(transactions)
        f.write("REGION-WISE PERFORMANCE\n")
        for region, data in region_data.items():
            f.write(f"{region}: ₹{data['sales']:,.2f} ({data['count']} transactions)\n")

        enriched_count = sum(1 for t in enriched if t['API_Match'])
        f.write("\nAPI ENRICHMENT SUMMARY\n")
        f.write(f"Successfully Enriched: {enriched_count}/{len(enriched)}\n")

    print(f"✓ Report generated: {output_file}")


def main():
    print("SALES ANALYTICS SYSTEM\n")

    transactions = read_sales_data("data/sales_data.txt")
    valid, invalid = validate_transactions(transactions)

    api_products = fetch_all_products()
    product_mapping = create_product_mapping(api_products)

    enriched = enrich_sales_data(valid, product_mapping)
    save_enriched_data(enriched)

    generate_sales_report(valid, enriched)

    print("\n✓ Process completed successfully")


if __name__ == "__main__":
    main()
