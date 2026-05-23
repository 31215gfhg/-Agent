from typing import List, Dict
from .base_agent import BaseAgent


class ParseAgent(BaseAgent):
    """Agent responsible for parsing and structuring paper metadata."""

    def __init__(self):
        super().__init__("ParseAgent")

    def run(self, papers: List[Dict]) -> List[Dict]:
        self.logger.info(f"Parsing {len(papers)} papers...")
        parsed = []
        for i, paper in enumerate(papers):
            structured = {
                "id": i + 1,
                "title": paper.get("title", "Untitled"),
                "abstract": paper.get("abstract", "No abstract available."),
                "url": paper.get("url", "#"),
                "year": paper.get("year"),
                "authors": paper.get("authors", []),
                "citations": paper.get("citations", 0),
                "key_points": self._extract_key_points(paper.get("abstract", "")),
                "methodology": self._extract_methodology(paper.get("abstract", "")),
                "findings": self._extract_findings(paper.get("abstract", "")),
            }
            parsed.append(structured)
        self.logger.info(f"Successfully parsed {len(parsed)} papers.")
        return parsed

    def _extract_key_points(self, abstract: str) -> str:
        sentences = [s.strip() for s in abstract.split(".") if len(s.strip()) > 20]
        return ". ".join(sentences[:3]) + "." if sentences else "N/A"

    def _extract_methodology(self, abstract: str) -> str:
        keywords = ["propose", "method", "approach", "framework", "model", "algorithm", "technique"]
        sentences = [s.strip() for s in abstract.split(".") if any(k in s.lower() for k in keywords)]
        return ". ".join(sentences[:2]) + "." if sentences else "Not explicitly described."

    def _extract_findings(self, abstract: str) -> str:
        keywords = ["result", "achieve", "outperform", "show", "demonstrate", "improve", "finding"]
        sentences = [s.strip() for s in abstract.split(".") if any(k in s.lower() for k in keywords)]
        return ". ".join(sentences[:2]) + "." if sentences else "Not explicitly described."
