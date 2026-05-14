import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import os

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, 'OnlineRetail.csv')
    
    print(f"Loading dataset from {dataset_path}...")
    try:
        # Online Retail dataset often requires 'unicode_escape' or 'ISO-8859-1' encoding
        df = pd.read_csv(dataset_path, encoding='unicode_escape')
    except FileNotFoundError:
        print(f"Error: Could not find '{dataset_path}'.")
        return

    print("Data loaded successfully.")
    print("\nDataset Info:")
    print(df.info())

    print("\nData Preprocessing...")
    # 1. Stripping spaces in the description
    df['Description'] = df['Description'].str.strip()
    
    # 2. Dropping rows that don't have an invoice number
    df.dropna(axis=0, subset=['InvoiceNo'], inplace=True)
    df['InvoiceNo'] = df['InvoiceNo'].astype('str')
    
    # 3. Removing credit transactions (those containing 'C')
    df = df[~df['InvoiceNo'].str.contains('C')]

    # 4. Filter for a specific country to make the dataset manageable and identify specific regional patterns.
    # France is commonly used for this dataset as it gives a good number of transactions.
    print("Consolidating the items into 1 transaction per row (Filtering for 'France')...")
    basket = (df[df['Country'] == 'France']
              .groupby(['InvoiceNo', 'Description'])['Quantity']
              .sum().unstack().reset_index().fillna(0)
              .set_index('InvoiceNo'))

    # 5. One-hot encoding the data
    def encode_units(x):
        if x <= 0:
            return 0
        if x >= 1:
            return 1
            
    # Apply the encoding
    # Use pandas vectorization if possible, but map/apply is standard here
    basket_sets = basket.apply(lambda col: col.map(encode_units))
    
    # 6. Removing the 'POSTAGE' item as it's not a real product that we want to find associations for
    if 'POSTAGE' in basket_sets.columns:
        basket_sets.drop('POSTAGE', inplace=True, axis=1)

    print("\nApplying Apriori algorithm...")
    # Generating frequent itemsets with a minimum support of 5%
    frequent_itemsets = apriori(basket_sets, min_support=0.05, use_colnames=True)

    print("Generating Association Rules...")
    # Generating the rules with their corresponding support, confidence, and lift
    rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)
    
    # Sorting the rules by confidence and lift
    rules = rules.sort_values(['confidence', 'lift'], ascending=[False, False])
    
    print("\nTop 10 Association Rules:")
    print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(10))

    # Save the rules to a CSV file
    rules_path = os.path.join(script_dir, 'association_rules_output.csv')
    rules.to_csv(rules_path, index=False)
    print(f"\nAll generated rules saved to '{rules_path}'")

    # Generate a Markdown report
    report_path = os.path.join(script_dir, 'assignment7_report.md')
    with open(report_path, 'w') as f:
        f.write("# Assignment 7: Association Rule Mining\n\n")
        f.write("## Overview\n")
        f.write("This assignment implements Market Basket Analysis using the **Apriori algorithm** on the `OnlineRetail.csv` dataset. The goal is to discover hidden patterns in customer purchasing behavior, specifically filtering for transactions in **France**.\n\n")
        f.write("## Methodology\n")
        f.write("1. **Data Cleaning:** Stripped empty spaces from descriptions, removed missing Invoice numbers, and excluded cancelled transactions (credit invoices).\n")
        f.write("2. **Data Transformation:** Aggregated data to form a transaction basket matrix, encoded quantities to 0s and 1s, and removed 'POSTAGE'.\n")
        f.write("3. **Frequent Itemsets:** Applied Apriori to find itemsets with at least **5% support**.\n")
        f.write("4. **Association Rules:** Generated rules filtering for a minimum **lift of 1**, ensuring the rules reflect genuine associations.\n\n")
        
        f.write("## Top 5 Association Rules Discovered\n")
        f.write("These rules are sorted by the highest confidence and lift.\n\n")
        
        f.write("| Antecedents | Consequents | Support | Confidence | Lift |\n")
        f.write("|---|---|---|---|---|\n")
        
        # Write top 5 rules to the report
        for index, row in rules.head(5).iterrows():
            antecedents = ", ".join(list(row['antecedents']))
            consequents = ", ".join(list(row['consequents']))
            support = f"{row['support']:.4f}"
            confidence = f"{row['confidence']:.4f}"
            lift = f"{row['lift']:.4f}"
            f.write(f"| {antecedents} | {consequents} | {support} | {confidence} | {lift} |\n")
        
        f.write("\n## Conclusion\n")
        f.write("The association rules reveal strong purchasing patterns, showing specific items that are frequently bought together. This information can be leveraged for cross-selling, promotional offers, and store layout optimization.")
        
    print(f"Assignment report saved as '{report_path}'")
    print("\nAssignment 7 Complete.")

if __name__ == "__main__":
    main()
