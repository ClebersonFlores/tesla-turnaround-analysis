import os
from src.data.financials_processing import process_financials

def main():
    print("Starting Tesla Turnaround Analysis Pipeline")

    raw_path = os.path.join("data_raw")
    processed_path = os.path.join("data_processed")
    os.makedirs(processed_path, exist_ok=True)

    financials, stock_yearly = process_financials(raw_path, processed_path)

    print("Pipeline completed successfully!")
    print(f"✅ Processed financials saved at: {processed_path}/tesla_financials_processed.csv")
    print(f"✅ Yearly stock prices saved at: {processed_path}/tesla_stock_yearly.csv")

if __name__ == "__main__":
    main()
