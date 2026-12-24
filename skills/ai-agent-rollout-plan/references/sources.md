# Sources: AI agent rollout plan

Reviewer: pending
Review date: pending

The method (stage ladder, metric set, oversight tests, permission levels, gate contents) is AICOL's own. The sources below support two terms and one boundary.

| # | Title | Publisher | Edition | URL | Retrieved | Re-verify by |
|---|---|---|---|---|---|---|
| 1 | Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1 | National Institute of Standards and Technology | January 2023 | https://doi.org/10.6028/NIST.AI.100-1 | 24 December 2026 | 24 March 2027 |
| 2 | Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1 | National Institute of Standards and Technology | July 2024 | https://doi.org/10.6028/NIST.AI.600-1 | 24 December 2026 | 24 March 2027 |
| 3 | AI Risk Management Framework programme page | National Institute of Standards and Technology | Page as served on 24 December 2026 | https://www.nist.gov/itl/ai-risk-management-framework | 24 December 2026 | 24 March 2027 |
| 4 | Regulation (EU) 2024/1689 (Artificial Intelligence Act) | European Union, Official Journal L series, 12 July 2024 | Consolidated text 02024R1689, version of 27 July 2026 (documentation tool, no legal effect; the Official Journal texts are authentic) | http://publications.europa.eu/resource/celex/02024R1689-20260727 | 24 December 2026 | 24 March 2027 |
| 5 | Regulation (EU) 2026/1744 (Digital Omnibus on AI) | European Union, Official Journal L series, 24 July 2026 | As published, dated 8 July 2026 | http://publications.europa.eu/resource/celex/32026R1744 | 24 December 2026 | 24 March 2027 |

## What was read, and how it is used

- **Source 1.** The framework's core has four functions: GOVERN, MAP, MEASURE and MANAGE. The plan's gates ask for register entries, which carry a function tag set in ai-risk-register.
- **Source 2.** The profile lists twelve risks, among them "Human-AI Configuration", described as arrangements of or interactions between a human and an AI system. `method.md` section 3 names that risk area as the reason the oversight design gets its own tests. The three tests themselves are AICOL's, not NIST's.
- **Source 3.** On the retrieval date the page stated that NIST released an initial public draft of version 2.0 of the framework on 9 December 2026, with comments due by 8 February 2027. The draft says additional guidelines may be needed for risks related to specific types of systems, naming generative and agentic ones. Version 1.0 is the published edition cited here; check at re-verification whether a final version 2.0 or an agent-specific profile has been issued.
- **Sources 4 and 5.** Read from the EU Publications Office repository, which holds the Official Journal publications; the EUR-Lex site did not serve pages to an automated reader on the retrieval date. The consolidated text has an Article 14 headed "Human oversight", which opens with a requirement about how high-risk AI systems are designed and developed, and an Article 50 headed "Transparency obligations for providers and deployers of certain AI systems". Regulation (EU) 2026/1744 amended the application dates in Article 113. This skill uses these facts only to draw its boundary: whether either article applies to a given agent, and from when, is for the organisation's legal owner. The plan records the classification status from the risk register and holds live action until it is recorded. It states no duty and no date.

## Not sourced, and therefore left out

- Error rates, resolution rates, review times or costs for any kind of agent. Every number in a plan is the user's.
- Sample-size formulas. The method asks the user to size samples with whoever does their statistics and to say when a sample is too small.
- Any technical security standard for agent permissions. The permission levels are a management vocabulary, not a security specification; the organisation's security function sets the technical controls.
