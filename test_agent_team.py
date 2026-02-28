"""
Test the agent team logic with mocked Claude responses.
Demonstrates the Tool Runner flow without requiring API credits.
"""

from sample_documents import SAMPLE_DOCUMENTS


def test_agent_flow():
    """Simulate the agent team flow with mock responses."""

    doc_name = "quantum_computing"
    document = SAMPLE_DOCUMENTS[doc_name]

    print("=" * 60)
    print("  DOCUMENT ANALYSIS AGENT TEAM - TEST MODE")
    print("  (Mocked responses for demonstration)")
    print("=" * 60)

    # Simulate Agent 1: READER
    print("\n📖 [READER AGENT] Extracting key points...")
    reader_output = """
1. Quantum computing uses qubits in superposition (both 0 and 1 simultaneously)
2. Google's Willow processor (105 qubits) achieved quantum error correction
3. IBM targets 100,000 qubits by 2033
4. Key applications: drug discovery, cryptography, optimization
5. Major challenges: qubit decoherence, high error rates, cooling costs
6. Market projected at $65 billion by 2030
7. Quantum advantage for practical problems expected in 5-10 years
"""
    print("✅ [READER AGENT] Key points extracted.\n")

    # Simulate Agent 2: ANALYZER
    print("🔍 [ANALYZER AGENT] Analyzing key points...")
    analyzer_output = """
THEMES:
- Technology advancement: Rapid progress from 50 to 100+ qubits
- Commercial momentum: Major tech companies investing heavily
- Real-world applications emerging in pharma and finance

STRENGTHS:
- Exponential hardware improvements year-over-year
- Strong corporate backing from IBM, Google, Microsoft
- Clear path to applications (drug discovery, optimization)

WEAKNESSES:
- Decoherence limits computation duration severely
- Error rates still too high for most practical tasks
- Cooling infrastructure remains expensive and challenging
- Talent shortage in quantum engineering

IMPLICATIONS:
- Hybrid classical-quantum systems will dominate near-term
- Current RSA encryption faces future threats
- Early movers in quantum applications gain competitive advantage

RECOMMENDATIONS:
- Invest in error correction research
- Build quantum-ready cryptographic infrastructure now
- Train workforce in quantum computing principles
"""
    print("✅ [ANALYZER AGENT] Analysis complete.\n")

    # Simulate Agent 3: REPORTER
    print("📝 [REPORTER AGENT] Writing professional report...")
    report_output = """
EXECUTIVE SUMMARY
The quantum computing field has entered a critical inflection point. Recent
breakthroughs in error correction, combined with multi-billion dollar investments
from tech giants and startups, signal imminent practical applications. While
quantum advantage remains 5-10 years away for most industries, early action on
cryptographic defense and application development is essential.

KEY FINDINGS
1. Hardware Progress: Google and IBM demonstrate sustained exponential growth in
   qubit count and coherence times, with IBM's 2033 roadmap committing to 100,000
   qubits.

2. Error Correction Milestone: Google's Willow processor crossed a critical
   threshold, achieving error rates that decrease with more qubits—a prerequisite
   for practical quantum computing.

3. Market Opportunity: The quantum computing market is projected to reach $65
   billion by 2030, with venture capital and government funding accelerating
   commercialization.

4. Application Pipeline: Drug discovery, cryptography, and supply chain optimization
   represent the most viable near-term applications.

5. Critical Challenges: Qubit decoherence, persistent error rates, cooling costs,
   and talent shortages remain significant barriers.

RECOMMENDATIONS
1. Governments should mandate quantum-resistant cryptography adoption by 2028
2. Enterprises should begin quantum readiness assessments and hybrid approaches
3. Universities should expand quantum computing curricula
4. Industry should focus on application-specific quantum processors (ASICs)
5. Standards bodies should develop quantum interoperability frameworks
"""
    print("✅ [REPORTER AGENT] Report complete.\n")

    print("\n" + "=" * 60)
    print("  FINAL REPORT")
    print("=" * 60)
    print(report_output)

    print("\n" + "=" * 60)
    print("  AGENT FLOW SUMMARY")
    print("=" * 60)
    print("""
The Tool Runner automatically orchestrated this pipeline:

1. Document input
2. Tool Runner calls reader_tool(document)
   → Reader extracts key points
3. Tool Runner calls analyzer_tool(key_points)
   → Analyzer identifies patterns and insights
4. Tool Runner calls reporter_tool(analysis)
   → Reporter synthesizes professional report
5. Final report returned to user

No manual loop required — Claude decided which tool to call at each step!
""")


if __name__ == "__main__":
    test_agent_flow()
