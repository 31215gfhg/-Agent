from typing import Dict
from .base_agent import BaseAgent
from src.config.settings import OPENAI_API_KEY, MODEL_NAME

try:
    import openai
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False


class SynthesizeAgent(BaseAgent):
    """Agent responsible for generating the final literature review report."""

    def __init__(self):
        super().__init__("SynthesizeAgent")
        self.client = None
        if HAS_OPENAI and OPENAI_API_KEY and not OPENAI_API_KEY.startswith("sk-your"):
            self.client = openai.OpenAI(api_key=OPENAI_API_KEY)

    def run(self, analysis: Dict, query: str = "") -> str:
        self.logger.info("Generating final literature review...")

        if self.client:
            return self._generate_with_llm(analysis, query)
        else:
            self.logger.warning("No OpenAI API key configured. Using template-based generation.")
            return self._generate_template(analysis, query)

    def _generate_with_llm(self, analysis: Dict, query: str) -> str:
        papers_summary = self._build_papers_summary(analysis["papers"])

        prompt = f"""You are an academic writing assistant. Based on the following analysis of {analysis['paper_count']} papers 
on the topic "{query}", write a comprehensive, well-structured literature review in Markdown format.

## Paper Summaries:
{papers_summary}

## Cross-Paper Analysis:
- Year Range: {analysis['year_range']}
- Total Citations: {analysis['total_citations']}

### Methodologies:
{analysis['methodologies']}

### Key Findings:
{analysis['findings']}

### Common Themes:
{analysis['themes']}

### Research Gaps:
{analysis['gaps']}

Write the literature review with the following sections:
1. **Abstract** - A 150-word summary
2. **Introduction** - Background and motivation
3. **Methodology** - How the review was conducted
4. **Key Findings** - Organized by theme
5. **Discussion** - Synthesis and implications
6. **Research Gaps & Future Directions**
7. **Conclusion**
8. **References** - List all papers

Make it academic in tone, well-cited, and approximately 1500-2000 words.
"""
        try:
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": "You are an expert academic writer specializing in literature reviews."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=4000,
            )
            return response.choices[0].message.content
        except Exception as e:
            self.logger.error(f"LLM generation failed: {e}")
            return self._generate_template(analysis, query)

    def _generate_template(self, analysis: Dict, query: str) -> str:
        papers_md = ""
        for p in analysis["papers"]:
            authors = ", ".join(p.get("authors", [])[:3])
            year = p.get("year", "N/A")
            citations = p.get("citations", 0)
            papers_md += f"- **{p['title']}** ({year}) - {authors} [Citations: {citations}]\n"
            papers_md += f"  - *Methodology*: {p.get('methodology', 'N/A')}\n"
            papers_md += f"  - *Key Findings*: {p.get('findings', 'N/A')}\n\n"

        return f"""# Literature Review: {query}

## Abstract
This literature review examines {analysis['paper_count']} papers published between {analysis['year_range']}, 
covering the topic of "{query}". The review identifies key methodologies, synthesizes major findings, 
highlights common themes, and identifies research gaps to guide future investigations.

## 1. Introduction
The field of {query} has attracted growing scholarly attention in recent years. With {analysis['total_citations']} 
cumulative citations across the reviewed papers, this area represents a significant and active research domain. 
This review systematically analyzes the current state of research to provide a comprehensive overview for 
researchers and practitioners.

## 2. Methodology
We conducted a systematic search and analysis of {analysis['paper_count']} papers. Each paper was evaluated 
for its methodology, key findings, and contributions to the field. Cross-paper comparison was performed 
to identify common themes, methodological trends, and research gaps.

## 3. Key Findings

### 3.1 Methodological Approaches
{analysis['methodologies']}

### 3.2 Major Results
{analysis['findings']}

## 4. Thematic Analysis
{analysis['themes']}

## 5. Research Gaps & Future Directions
{analysis['gaps']}

## 6. Conclusion
This review highlights the rapid progress in {query} research. While significant advances have been made, 
particularly in methodology and benchmark performance, important gaps remain in real-world deployment, 
multilingual coverage, and long-term evaluation. Future research should address these gaps to advance 
the field toward practical, equitable, and robust solutions.

## References
{papers_md}
"""

    def _build_papers_summary(self, papers):
        summaries = []
        for i, p in enumerate(papers, 1):
            authors = ", ".join(p.get("authors", [])[:3])
            summaries.append(
                f"{i}. \"{p['title']}\" ({p.get('year', 'N/A')}) by {authors}\n"
                f"   Abstract: {p.get('abstract', 'N/A')[:200]}...\n"
                f"   Methodology: {p.get('methodology', 'N/A')}\n"
                f"   Findings: {p.get('findings', 'N/A')}"
            )
        return "\n".join(summaries)
