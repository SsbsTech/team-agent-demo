"""
Sample documents for testing the Document Analysis Agent Team.
"""

SAMPLE_DOCUMENTS = {
    "quantum_computing": (
        "Quantum computing represents a fundamental shift in computational paradigms. "
        "Unlike classical computers that use bits (0 or 1), quantum computers leverage "
        "qubits that can exist in superposition, representing both states simultaneously. "
        "Recent breakthroughs include Google's 105-qubit Willow processor achieving "
        "quantum error correction below threshold, and IBM's roadmap targeting 100,000 "
        "qubits by 2033. Key applications include drug discovery, where quantum "
        "simulations can model molecular interactions impossible for classical computers, "
        "cryptography, where Shor's algorithm threatens current RSA encryption, and "
        "optimization problems in logistics and finance. However, significant challenges "
        "remain: qubit decoherence limits computation time, error rates are still high, "
        "and maintaining near-absolute-zero temperatures is costly. The quantum computing "
        "market is projected to reach $65 billion by 2030. Major players include IBM, "
        "Google, Microsoft, and startups like IonQ and Rigetti. Experts suggest quantum "
        "advantage for practical problems is still 5-10 years away, though hybrid "
        "classical-quantum approaches are already showing promise."
    ),

    "ai_agents": (
        "AI agents represent the next evolution beyond chatbots and copilots. Unlike "
        "traditional AI systems that respond to single prompts, agents can plan, use "
        "tools, and execute multi-step workflows autonomously. The agent architecture "
        "typically consists of a foundation model (the brain), a set of tools (APIs, "
        "databases, code execution), and a reasoning loop that decides what to do next. "
        "Leading frameworks include LangChain, CrewAI, and Anthropic's Claude Agent SDK. "
        "Real-world deployments include customer service agents that resolve tickets "
        "end-to-end, coding agents that write and debug software, and research agents "
        "that synthesize information from multiple sources. Key challenges include "
        "reliability (agents can go off-track), safety (autonomous actions need guardrails), "
        "cost (multiple LLM calls per task), and evaluation (measuring agent performance "
        "is harder than measuring single-turn accuracy). Enterprise adoption is growing "
        "rapidly, with 60% of Fortune 500 companies piloting agent systems in 2025. "
        "The consensus is that agents will transform knowledge work much as robotics "
        "transformed manufacturing."
    ),

    "climate_technology": (
        "Climate technology has entered a critical scaling phase as global temperatures "
        "continue to rise. Solar energy costs have dropped 90% since 2010, making it "
        "the cheapest source of electricity in most markets. Battery storage technology "
        "is advancing rapidly, with solid-state batteries promising 2-3x the energy "
        "density of current lithium-ion cells by 2027. Carbon capture and storage (CCS) "
        "is gaining traction, with direct air capture facilities like Climeworks' Orca "
        "plant in Iceland removing CO2 directly from the atmosphere, though at $600-1000 "
        "per ton it remains expensive. Green hydrogen produced via electrolysis is "
        "emerging as a solution for hard-to-decarbonize sectors like steel, cement, and "
        "shipping. Nuclear fusion saw a historic milestone with the National Ignition "
        "Facility achieving net energy gain in 2022, though commercial fusion remains "
        "decades away. Climate tech investment reached $120 billion in 2024, with "
        "venture capital increasingly focused on carbon removal, sustainable aviation "
        "fuel, and grid-scale storage. Policy support through the Inflation Reduction "
        "Act and EU Green Deal is accelerating deployment, but the pace of transition "
        "still falls short of Paris Agreement targets."
    ),
}
