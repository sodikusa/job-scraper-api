import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, WebDriverException
from typing import List
from scrapers.base import ScraperBase
from .models import JobPost

class UpworkPageScraper(ScraperBase):
    def __init__(self, driver, urls: List[str]):
        self.driver = driver
        self.urls = urls

    def scrape_job_page(self, url: str) -> dict:
        try:
            self.driver.get(url)
            time.sleep(2)
            return {
                "title": self.driver.find_element(By.CSS_SELECTOR, "h1").text,
                "description": self.driver.find_element(By.CSS_SELECTOR, "[data-test='job-description']").text,
                "skills": ", ".join(el.text for el in self.driver.find_elements(By.CSS_SELECTOR, ".up-skill-badge")),
                "url": url
            }
        except (TimeoutException, WebDriverException) as e:
            return {"url": url, "error": str(e)}

    def scrape(self) -> List[dict]:
        return [self.scrape_job_page(url) for url in self.urls]
        return {"url": url, "error": "Not implemented in RSS"}     