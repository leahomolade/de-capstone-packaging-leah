from omnicart_pipeline.config import ConfigManager
from omnicart_pipeline.api_client import APIClient
from omnicart_pipeline.data_enricher import DataEnricher
from omnicart_pipeline.data_analyzer import DataAnalyzer

class Pipeline:
    def __init__(self, config_path="omnicart_pipeline/pipeline.cfg"):
        """
        Initialize the pipeline with the configuration file.
        """
        self.config = ConfigManager(config_path)
        self.api_client = APIClient(self.config)
        self.enricher = None
        self.analyzer = None

    def run(self):
        """
        Run the full ETL pipeline:
        1. Fetch products and users
        2. Enrich the data
        3. Analyze per-seller statistics
        4. Save results to JSON
        """
        print("Pipeline execution started...")

        # Fetch data
        print("Fetching products...")
        products = self.api_client.get_all_products()
        
        print("Fetching users...")
        users = self.api_client.get_all_users()

        # Enrich data
        print("Enriching data...")
        self.enricher = DataEnricher(products, users)
        enriched_df = self.enricher.enrich()

        # Analyze data
        print("Generating analysis...")
        self.analyzer = DataAnalyzer(enriched_df)
        analysis = self.analyzer.analyze()

        # Save results
        self.analyzer.save_to_json(analysis)

        print("Pipeline complete. Report saved to seller_performance_report.json")
