# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from abc import ABC, abstractmethod

class GenericScraper(ABC):
    """
    Abstract scraper interface defining common methods.
    """
    @abstractmethod
    def scrape_all_tickers(self, **kwargs):
        pass

    @abstractmethod
    def run(self, **kwargs):
        pass