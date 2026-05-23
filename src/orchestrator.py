from src.agents.fetch_agent import FetchAgent
from src.agents.parse_agent import ParseAgent
from src.agents.compare_agent import CompareAgent
from src.agents.synthesize_agent import SynthesizeAgent


class LiteratureReviewOrchestrator:
    """Orchestrator that coordinates all agents in the literature review pipeline."""

    def __init__(self):
        self.fetcher = FetchAgent()
        self.parser = ParseAgent()
        self.analyzer = CompareAgent()
        self.synthesizer = SynthesizeAgent()

    def run(self, query: str) -> str:
        """Execute the full literature review pipeline."""
        # Step 1: Fetch papers
        papers = self.fetcher.run(query)

        # Step 2: Parse and structure
        parsed = self.parser.run(papers)

        # Step 3: Compare and analyze
        analysis = self.analyzer.run(parsed)

        # Step 4: Synthesize final review
        review = self.synthesizer.run(analysis, query=query)

        return review
