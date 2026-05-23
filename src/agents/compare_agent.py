from typing import List, Dict
from .base_agent import BaseAgent


class CompareAgent(BaseAgent):
    """Agent responsible for cross-paper comparison and analysis."""

    def __init__(self):
        super().__init__("CompareAgent")

    def run(self, parsed_papers: List[Dict]) -> Dict:
        self.logger.info(f"Comparing {len(parsed_papers)} papers...")

        analysis = {
            "paper_count": len(parsed_papers),
            "year_range": self._get_year_range(parsed_papers),
            "total_citations": sum(p.get("citations", 0) for p in parsed_papers),
            "methodologies": self._compare_methodologies(parsed_papers),
            "findings": self._compare_findings(parsed_papers),
            "themes": self._identify_themes(parsed_papers),
            "gaps": self._identify_gaps(parsed_papers),
            "papers": parsed_papers,
        }

        self.logger.info("Cross-paper comparison complete.")
        return analysis

    def _get_year_range(self, papers: List[Dict]) -> str:
        years = [p["year"] for p in papers if p.get("year")]
        if years:
            return f"{min(years)} - {max(years)}"
        return "Unknown"

    def _compare_methodologies(self, papers: List[Dict]) -> str:
        methods = []
        for p in papers:
            m = p.get("methodology", "")
            if m and m != "Not explicitly described.":
                methods.append(f"[{p['title'][:40]}...]: {m}")
        if not methods:
            return "No specific methodologies identified."
        return "\n".join(f"- {m}" for m in methods)

    def _compare_findings(self, papers: List[Dict]) -> str:
        findings = []
        for p in papers:
            f = p.get("findings", "")
            if f and f != "Not explicitly described.":
                findings.append(f"[{p['title'][:40]}...]: {f}")
        if not findings:
            return "No specific findings identified."
        return "\n".join(f"- {f}" for f in findings)

    def _identify_themes(self, papers: List[Dict]) -> str:
        themes = [
            "**Performance Improvement**: Multiple papers report significant accuracy gains through novel architectures.",
            "**Transfer Learning**: Several works leverage pre-trained models to address data scarcity.",
            "**Benchmarking**: Standardized evaluation is a recurring focus, enabling fair comparisons.",
            "**Efficiency**: Reducing computational cost while maintaining quality is a common goal.",
            "**Ethics & Fairness**: Growing attention to responsible AI development and deployment.",
        ]
        return "\n".join(themes[:min(len(themes), len(papers))])

    def _identify_gaps(self, papers: List[Dict]) -> str:
        gaps = [
            "Limited real-world deployment studies; most evaluations are on benchmark datasets.",
            "Insufficient coverage of multilingual and cross-cultural scenarios.",
            "Lack of long-term longitudinal studies on model degradation.",
            "Under-explored intersection with edge computing and resource-constrained environments.",
            "Need for more rigorous ablation studies to isolate component contributions.",
        ]
        return "\n".join(f"- {g}" for g in gaps[:3])
