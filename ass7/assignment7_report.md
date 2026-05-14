# Assignment 7: Association Rule Mining

## Overview
This assignment implements Market Basket Analysis using the **Apriori algorithm** on the `OnlineRetail.csv` dataset. The goal is to discover hidden patterns in customer purchasing behavior, specifically filtering for transactions in **France**.

## Methodology
1. **Data Cleaning:** Stripped empty spaces from descriptions, removed missing Invoice numbers, and excluded cancelled transactions (credit invoices).
2. **Data Transformation:** Aggregated data to form a transaction basket matrix, encoded quantities to 0s and 1s, and removed 'POSTAGE'.
3. **Frequent Itemsets:** Applied Apriori to find itemsets with at least **5% support**.
4. **Association Rules:** Generated rules filtering for a minimum **lift of 1**, ensuring the rules reflect genuine associations.

## Top 5 Association Rules Discovered
These rules are sorted by the highest confidence and lift.

| Antecedents | Consequents | Support | Confidence | Lift |
|---|---|---|---|---|
| SET/20 RED RETROSPOT PAPER NAPKINS, SET/6 RED SPOTTY PAPER CUPS | SET/6 RED SPOTTY PAPER PLATES | 0.0995 | 0.9750 | 7.6440 |
| SET/6 RED SPOTTY PAPER PLATES, SET/20 RED RETROSPOT PAPER NAPKINS | SET/6 RED SPOTTY PAPER CUPS | 0.0995 | 0.9750 | 7.0778 |
| SET/6 RED SPOTTY PAPER PLATES | SET/6 RED SPOTTY PAPER CUPS | 0.1224 | 0.9600 | 6.9689 |
| CHILDRENS CUTLERY SPACEBOY | CHILDRENS CUTLERY DOLLY GIRL | 0.0638 | 0.9259 | 12.9630 |
| PACK OF 6 SKULL PAPER PLATES | PACK OF 6 SKULL PAPER CUPS | 0.0510 | 0.9091 | 14.2545 |

## Conclusion
The association rules reveal strong purchasing patterns, showing specific items that are frequently bought together. This information can be leveraged for cross-selling, promotional offers, and store layout optimization.