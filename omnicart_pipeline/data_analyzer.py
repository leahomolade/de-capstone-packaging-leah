import pandas as pd

class DataAnalyzer:
    def __init__(self, enriched_df: pd.DataFrame):
        """
        Initialize the analyzer with the enriched DataFrame.
        """
        self.df = enriched_df

    def analyze(self):
        """
        Analyze the enriched data and compute per-seller stats.
        Returns a dictionary keyed by seller username.
        """
        results = {}

        grouped = self.df.groupby("username")

        for username, group in grouped:
            total_revenue = group["revenue"].sum()
            total_products_sold = group.shape[0]
            average_price = group["price"].mean()
            
            results[username] = {
                "total_revenue": total_revenue,
                "total_products_sold": total_products_sold,
                "average_price": average_price
            }

        return results

    def save_to_json(self, analysis_dict, filepath="seller_performance_report.json"):
        """
        Save the analysis to a JSON file.
        """
        import json
        with open(filepath, "w") as f:
            json.dump(analysis_dict, f, indent=4)
