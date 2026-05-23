import streamlit as st
from src.orchestrator import LiteratureReviewOrchestrator


def main():
    st.set_page_config(
        page_title="Literature Review Agent",
        page_icon="📚",
        layout="wide",
    )

    st.title("📚 Literature Review Agent")
    st.markdown("*AI-powered multi-agent system for automated literature reviews*")

    st.divider()

    col1, col2 = st.columns([3, 1])
    with col1:
        query = st.text_input(
            "🔍 Enter your research topic:",
            placeholder="e.g., Large Language Models in Education",
        )
    with col2:
        num_papers = st.slider("Max papers", 3, 20, 5)

    if st.button("🚀 Generate Literature Review", type="primary", use_container_width=True):
        if not query:
            st.error("Please enter a research topic.")
            return

        progress = st.progress(0, text="Initializing agents...")

        try:
            progress.progress(10, text="🔍 FetchAgent: Searching for papers...")
            orchestrator = LiteratureReviewOrchestrator()
            # We override limit via direct call
            papers = orchestrator.fetcher.run(query, limit=num_papers)

            progress.progress(30, text="📄 ParseAgent: Analyzing paper content...")
            parsed = orchestrator.parser.run(papers)

            progress.progress(60, text="🔬 CompareAgent: Cross-paper analysis...")
            analysis = orchestrator.analyzer.run(parsed)

            progress.progress(80, text="✍️ SynthesizeAgent: Generating review...")
            review = orchestrator.synthesizer.run(analysis, query=query)

            progress.progress(100, text="✅ Complete!")
            st.divider()
            st.markdown(review)

            # Show sidebar with stats
            with st.sidebar:
                st.header("📊 Review Statistics")
                st.metric("Papers Analyzed", analysis["paper_count"])
                st.metric("Year Range", analysis["year_range"])
                st.metric("Total Citations", analysis["total_citations"])

        except Exception as e:
            st.error(f"An error occurred: {e}")
            progress.progress(100, text="❌ Failed")


if __name__ == "__main__":
    main()

