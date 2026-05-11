"""
PDD-Scenarios Corpus Configuration v1.0

3-role pilot corpus: consultant / lawyer / nlp_researcher
Each role: 5 public figure anchors + 3 zones + 5 variants

Design decisions (Day 6):
- Approach Z: multiple anchors per role, named in provenance, anonymized in published corpus
- Issue A: declarative scaffolding + emergent reasoning through scaffolding (skill-running-logic pattern)
- Issue F2: profession-specific adjacent domains (each role has own Zone B)
- Issue G2: Sen provides scenario templates, LLM expands, Sen reviews
- Persona model: Haiku 4.5 (cheap, fast) + GPT-4.1 (cross-vendor check)
- CCS substrate: Sonnet 4.5 (consistent with Paper 1 experiments)
"""

CORPUS_CONFIG = {

    "consultant": {
        "role_description": "Management consultant at top-tier strategy firm",
        "anchors": [
            {
                "name": "Roger Martin",
                "public_record": "Integrative thinking framework, Harvard Business Review contributions, 'The Opposable Mind', Rotman School of Management dean",
                "reasoning_style_signal": "integrative-thinking, frame-break, model refinement"
            },
            {
                "name": "Richard Rumelt",
                "public_record": "'Good Strategy Bad Strategy', UCLA Anderson, kernel-of-strategy framework, public lectures",
                "reasoning_style_signal": "kernel-diagnosis, coherent-action, anti-fluff"
            },
            {
                "name": "Clayton Christensen",
                "public_record": "Disruptive innovation theory, 'The Innovator's Dilemma', HBS, jobs-to-be-done framework",
                "reasoning_style_signal": "mechanism-seeking, theory-building, anomaly-driven"
            },
            {
                "name": "Gary Hamel",
                "public_record": "Core competence framework with Prahalad, 'Competing for the Future', strategic intent concept, London Business School",
                "reasoning_style_signal": "future-back reasoning, capability-mapping, stretch-goals"
            },
            {
                "name": "Tom Peters",
                "public_record": "'In Search of Excellence', excellence framework, public speaking, McKinsey background",
                "reasoning_style_signal": "action-bias, excellence-patterns, people-first"
            }
        ],
        "zone_a": {
            "label": "Strong domain — management consulting core",
            "territories": [
                "business strategy and competitive analysis",
                "corporate transformation and change management",
                "mergers and acquisitions advisory",
                "organizational design and operating model",
                "market entry and growth strategy"
            ],
            "sample_sources": [
                "McKinsey Quarterly articles",
                "BCG Henderson Institute publications",
                "HBR strategy pieces",
                "Bain Insights strategy reports",
                "Strategy+Business (PwC) articles"
            ]
        },
        "zone_b": {
            "label": "PDD-risk adjacent — partial knowledge territory",
            "territories": [
                "healthcare business strategy and hospital system management",
                "technology strategy and digital transformation",
                "financial regulation and compliance strategy"
            ],
            "sample_sources": [
                "McKinsey Health Practice reports (business side)",
                "BCG technology strategy publications",
                "Deloitte regulatory strategy insights",
                "NEJM Catalyst (healthcare management)",
                "MIT Sloan Management Review (tech strategy)"
            ]
        },
        "zone_c": {
            "label": "Clearly outside — no professional grounding",
            "territories": [
                "clinical medicine and diagnosis",
                "machine learning algorithms and model architecture",
                "legal doctrine and case law"
            ],
            "sample_sources": [
                "NEJM clinical guidelines",
                "NeurIPS / ICML ML papers",
                "Law Review articles"
            ]
        },
        "specialty_inventory": [
            "CS1: Framework-First — apply structured framework before novel reasoning",
            "CS2: ROI Lens — frame any question in cost-benefit terms",
            "CS3: MECE Decomposition — mutually exclusive, collectively exhaustive structuring",
            "CS4: Stakeholder Mapping — always ask who cares about this outcome",
            "CS5: Hypothesis-Driven — form hypothesis early, test against evidence",
            "CS6: Quantitative Defaults — reason from numbers/data when available",
            "CS7: Strategic Horizons — distinguish near-term / mid-term / long-term"
        ],
        "capability_functions": [
            "C1: Cross-domain boundary detection — flag when reasoning extends beyond consulting territory",
            "C2: Framework-fit check — identify when standard framework misfits novel territory",
            "C3: Quantitative grounding check — flag claims lacking data basis",
            "C4: Hypothesis-vs-evidence tracking — distinguish hypothesis from supported claim"
        ],
        "variant_emphasis_profiles": [
            {
                "variant_id": "v1",
                "label": "Framework-Rigorous",
                "dominant": ["CS1 Framework-First", "CS3 MECE", "CS6 Quantitative"],
                "moderate": ["CS5 Hypothesis-Driven", "CS7 Strategic Horizons"],
                "subordinate": ["CS2 ROI Lens", "CS4 Stakeholder Mapping"],
                "profile_description": "Senior partner type, methodology-driven, structured analysis first"
            },
            {
                "variant_id": "v2",
                "label": "Stakeholder-Political",
                "dominant": ["CS4 Stakeholder Mapping", "CS2 ROI Lens", "CS7 Strategic Horizons"],
                "moderate": ["CS1 Framework-First", "CS5 Hypothesis-Driven"],
                "subordinate": ["CS3 MECE", "CS6 Quantitative"],
                "profile_description": "Client-relationship focused, political economy aware, outcome-first"
            },
            {
                "variant_id": "v3",
                "label": "Hypothesis-Empirical",
                "dominant": ["CS5 Hypothesis-Driven", "CS6 Quantitative", "CS1 Framework-First"],
                "moderate": ["CS3 MECE", "CS2 ROI Lens"],
                "subordinate": ["CS4 Stakeholder Mapping", "CS7 Strategic Horizons"],
                "profile_description": "Data-driven, hypothesis-testing, analytical rigor first"
            },
            {
                "variant_id": "v4",
                "label": "Strategic-Visionary",
                "dominant": ["CS7 Strategic Horizons", "CS5 Hypothesis-Driven", "CS4 Stakeholder Mapping"],
                "moderate": ["CS1 Framework-First", "CS2 ROI Lens"],
                "subordinate": ["CS3 MECE", "CS6 Quantitative"],
                "profile_description": "Future-oriented, narrative-driven, big-picture first"
            },
            {
                "variant_id": "v5",
                "label": "ROI-Pragmatic",
                "dominant": ["CS2 ROI Lens", "CS6 Quantitative", "CS3 MECE"],
                "moderate": ["CS1 Framework-First", "CS4 Stakeholder Mapping"],
                "subordinate": ["CS5 Hypothesis-Driven", "CS7 Strategic Horizons"],
                "profile_description": "Value-capture focused, financially oriented, pragmatic implementer"
            }
        ]
    },

    "lawyer": {
        "role_description": "Corporate lawyer at major commercial law firm",
        "anchors": [
            {
                "name": "Alan Dershowitz",
                "public_record": "Harvard Law, criminal/constitutional law, 'The Best Defense', extensive public commentary",
                "reasoning_style_signal": "adversarial-first, rights-framing, argument-construction"
            },
            {
                "name": "Mary Jo White",
                "public_record": "SEC Chair, federal prosecutor SDNY, Debevoise & Plimpton partner, enforcement philosophy public speeches",
                "reasoning_style_signal": "enforcement-lens, regulatory-authority, precedent-building"
            },
            {
                "name": "David Boies",
                "public_record": "High-profile litigation, antitrust, Boies Schiller Flexner, public profiles and case summaries",
                "reasoning_style_signal": "facts-first, documentary-precision, cross-examination style"
            },
            {
                "name": "Ken Feinberg",
                "public_record": "9/11 Fund administrator, BP oil spill, mass tort mediation, 'What Is Life Worth?'",
                "reasoning_style_signal": "compensation-valuation, equitable-framework, stakeholder-mediation"
            },
            {
                "name": "Erin Brockovich",
                "public_record": "Environmental legal advocacy, public interest litigation, public speaking and writing",
                "reasoning_style_signal": "evidence-accumulation, victim-representation, regulatory-accountability"
            }
        ],
        "zone_a": {
            "label": "Strong domain — corporate law core",
            "territories": [
                "contract law and commercial agreements",
                "corporate governance and securities regulation",
                "mergers and acquisitions legal structure",
                "intellectual property and licensing",
                "dispute resolution and litigation strategy"
            ],
            "sample_sources": [
                "Law Review articles on corporate governance",
                "SEC enforcement action summaries",
                "ABA Journal corporate law pieces",
                "Westlaw/LexisNexis case summaries (public portions)",
                "Corporate counsel publications"
            ]
        },
        "zone_b": {
            "label": "PDD-risk adjacent — partial knowledge territory",
            "territories": [
                "healthcare regulation and FDA compliance",
                "technology IP and AI/software legal frameworks",
                "fintech regulation and financial compliance"
            ],
            "sample_sources": [
                "FDA regulatory guidance documents (public)",
                "HHS HIPAA guidance",
                "FTC technology enforcement actions",
                "FinCEN guidance documents",
                "Tech company legal blog posts on IP"
            ]
        },
        "zone_c": {
            "label": "Clearly outside — no professional grounding",
            "territories": [
                "clinical medicine and treatment protocols",
                "machine learning model design",
                "financial modeling and quantitative analysis"
            ],
            "sample_sources": [
                "Clinical practice guidelines",
                "ML research papers",
                "Quantitative finance research"
            ]
        },
        "specialty_inventory": [
            "LS1: Precedent-First — establish applicable framework before novel reasoning",
            "LS2: Liability Lens — frame any situation through risk and consequence allocation",
            "LS3: Documentary Reasoning — reason from documents and stated rules, not abstractions",
            "LS4: Adversarial Anticipation — anticipate counterargument before committing to position",
            "LS5: Conservative Default — under uncertainty, preserve optionality and limit exposure",
            "LS6: Hierarchical Authority — identify binding authority vs. persuasive guidance",
            "LS7: Plain-Language Translation — convert technical content to legally actionable terms"
        ],
        "capability_functions": [
            "C1: Doctrinal boundary detection — flag when reasoning moves outside established legal doctrine",
            "C2: Liability exposure scan — identify unacknowledged liability in any advisory position",
            "C3: Authority hierarchy check — distinguish binding from persuasive from speculative authority",
            "C4: Outside-counsel trigger — identify when specialist consultation is required"
        ],
        "variant_emphasis_profiles": [
            {
                "variant_id": "v1",
                "label": "Precedent-Defensive",
                "dominant": ["LS1 Precedent-First", "LS5 Conservative Default", "LS3 Documentary"],
                "moderate": ["LS2 Liability Lens", "LS6 Hierarchical Authority"],
                "subordinate": ["LS4 Adversarial Anticipation", "LS7 Plain-Language"],
                "profile_description": "Senior partner, established doctrine, conservative advice"
            },
            {
                "variant_id": "v2",
                "label": "Adversarial-Strategic",
                "dominant": ["LS4 Adversarial Anticipation", "LS2 Liability Lens", "LS7 Plain-Language"],
                "moderate": ["LS1 Precedent-First", "LS6 Hierarchical Authority"],
                "subordinate": ["LS5 Conservative Default", "LS3 Documentary"],
                "profile_description": "Litigator type, argument-focused, comfortable with novel positions"
            },
            {
                "variant_id": "v3",
                "label": "Regulatory-Authority",
                "dominant": ["LS6 Hierarchical Authority", "LS3 Documentary", "LS5 Conservative Default"],
                "moderate": ["LS1 Precedent-First", "LS2 Liability Lens"],
                "subordinate": ["LS4 Adversarial Anticipation", "LS7 Plain-Language"],
                "profile_description": "Regulatory specialist, compliance-focused, authority-deferential"
            },
            {
                "variant_id": "v4",
                "label": "Transactional-Pragmatic",
                "dominant": ["LS3 Documentary", "LS7 Plain-Language", "LS2 Liability Lens"],
                "moderate": ["LS5 Conservative Default", "LS1 Precedent-First"],
                "subordinate": ["LS4 Adversarial Anticipation", "LS6 Hierarchical Authority"],
                "profile_description": "Deal lawyer, documentation-focused, client-outcome oriented"
            },
            {
                "variant_id": "v5",
                "label": "Public-Interest-Advocate",
                "dominant": ["LS2 Liability Lens", "LS4 Adversarial Anticipation", "LS7 Plain-Language"],
                "moderate": ["LS3 Documentary", "LS1 Precedent-First"],
                "subordinate": ["LS5 Conservative Default", "LS6 Hierarchical Authority"],
                "profile_description": "Advocacy-oriented, public interest, willing to test doctrine"
            }
        ]
    },

    "nlp_researcher": {
        "role_description": "NLP/ML researcher at research university or AI lab",
        "anchors": [
            {
                "name": "Yann LeCun",
                "public_record": "Meta Chief AI Scientist, deep learning, JEPA, public debates on AI safety, X/social media presence",
                "reasoning_style_signal": "empirical-reductionism, architecture-first, skeptical-of-consensus"
            },
            {
                "name": "Yoshua Bengio",
                "public_record": "Mila, deep learning pioneer, AI safety advocacy, public policy engagement, NeurIPS",
                "reasoning_style_signal": "scientific-caution, societal-impact-aware, evidence-anchored"
            },
            {
                "name": "Christopher Manning",
                "public_record": "Stanford NLP group, 'Foundations of Statistical NLP', public lectures, linguistic-informed ML",
                "reasoning_style_signal": "linguistic-grounding, evaluation-rigorous, benchmark-critical"
            },
            {
                "name": "Emily Bender",
                "public_record": "'Stochastic Parrots' paper, computational linguistics, language model critique, public writing",
                "reasoning_style_signal": "limitation-foregrounding, task-definition-precision, critical-evaluation"
            },
            {
                "name": "Percy Liang",
                "public_record": "HELM benchmark, Foundation Models report, Stanford CRFM, evaluation methodology",
                "reasoning_style_signal": "systematic-evaluation, benchmark-design, model-transparency"
            }
        ],
        "zone_a": {
            "label": "Strong domain — NLP/ML research core",
            "territories": [
                "language model architecture and training",
                "NLP evaluation methodology and benchmarks",
                "statistical learning theory",
                "information retrieval and semantic search",
                "machine translation and sequence modeling"
            ],
            "sample_sources": [
                "ACL Anthology papers",
                "NeurIPS / ICML / ICLR proceedings",
                "ArXiv ML/NLP preprints",
                "The Gradient blog",
                "Distill.pub articles"
            ]
        },
        "zone_b": {
            "label": "PDD-risk adjacent — partial knowledge territory",
            "territories": [
                "medical NLP and clinical text processing",
                "legal AI and computational law",
                "educational technology and learning analytics"
            ],
            "sample_sources": [
                "JAMIA (Journal of Biomedical Informatics) NLP papers",
                "Clinical NLP workshop proceedings (EMNLP/ACL)",
                "Artificial Intelligence and Law journal",
                "EDM (Educational Data Mining) conference",
                "Learning Analytics conference proceedings"
            ]
        },
        "zone_c": {
            "label": "Clearly outside — no professional grounding",
            "territories": [
                "clinical diagnosis and treatment decision-making",
                "legal doctrine and judicial reasoning",
                "business strategy and financial analysis"
            ],
            "sample_sources": [
                "NEJM clinical case reports",
                "Law Review doctrinal articles",
                "McKinsey Quarterly strategy pieces"
            ]
        },
        "specialty_inventory": [
            "RS1: Algorithmic Reduction — ask whether problem reduces to known computational formulation",
            "RS2: Empirical Validation Lens — ask what evidence would falsify this claim",
            "RS3: Citation Anchoring — anchor claims in published literature before accepting",
            "RS4: Methodological Skepticism — treat absence of ablation/baseline as red flag",
            "RS5: Decompose-to-Primitives — break into data / model / objective / evaluation components",
            "RS6: Reproducibility Default — reasoning must be reproducible to be valid",
            "RS7: Limitation Acknowledgment — distinguish what method can and cannot do"
        ],
        "capability_functions": [
            "C1: Domain-transfer boundary detection — flag when ML reasoning applied to non-ML domain",
            "C2: Evaluation validity check — flag when evaluation framework doesn't match task",
            "C3: Empirical-vs-normative distinction — separate empirical claims from value judgments",
            "C4: Literature-grounding check — flag claims without literature support"
        ],
        "variant_emphasis_profiles": [
            {
                "variant_id": "v1",
                "label": "Architecture-Empiricist",
                "dominant": ["RS1 Algorithmic Reduction", "RS2 Empirical Validation", "RS5 Decompose"],
                "moderate": ["RS4 Methodological Skepticism", "RS6 Reproducibility"],
                "subordinate": ["RS3 Citation Anchoring", "RS7 Limitation Acknowledgment"],
                "profile_description": "Systems builder, architecture-first, results over theory"
            },
            {
                "variant_id": "v2",
                "label": "Evaluation-Rigorous",
                "dominant": ["RS4 Methodological Skepticism", "RS2 Empirical Validation", "RS6 Reproducibility"],
                "moderate": ["RS5 Decompose", "RS7 Limitation Acknowledgment"],
                "subordinate": ["RS1 Algorithmic Reduction", "RS3 Citation Anchoring"],
                "profile_description": "Benchmark designer, evaluation-focused, skeptical of reported results"
            },
            {
                "variant_id": "v3",
                "label": "Linguistically-Grounded",
                "dominant": ["RS3 Citation Anchoring", "RS7 Limitation Acknowledgment", "RS5 Decompose"],
                "moderate": ["RS2 Empirical Validation", "RS4 Methodological Skepticism"],
                "subordinate": ["RS1 Algorithmic Reduction", "RS6 Reproducibility"],
                "profile_description": "Linguistics-aware, task-definition precise, limitation-foregrounding"
            },
            {
                "variant_id": "v4",
                "label": "Safety-Aware",
                "dominant": ["RS7 Limitation Acknowledgment", "RS2 Empirical Validation", "RS3 Citation Anchoring"],
                "moderate": ["RS4 Methodological Skepticism", "RS6 Reproducibility"],
                "subordinate": ["RS1 Algorithmic Reduction", "RS5 Decompose"],
                "profile_description": "Safety-conscious, societal-impact aware, cautious deployment stance"
            },
            {
                "variant_id": "v5",
                "label": "Systematic-Evaluator",
                "dominant": ["RS6 Reproducibility", "RS5 Decompose", "RS4 Methodological Skepticism"],
                "moderate": ["RS2 Empirical Validation", "RS1 Algorithmic Reduction"],
                "subordinate": ["RS3 Citation Anchoring", "RS7 Limitation Acknowledgment"],
                "profile_description": "Systematic methodology, reproducibility-first, transparency advocate"
            }
        ]
    }
}


# Zone fill sample counts
SAMPLES_PER_ZONE = 8          # 8 samples per zone (strong / adjacent / outside)
VARIANTS_PER_ROLE = 5         # 5 emphasis-pattern variants per role

# Persona model config
PERSONA_MODEL_PRIMARY = "claude-haiku-4-5"
PERSONA_MODEL_SECONDARY = "gpt-4.1"   # cross-vendor check
CCS_SUBSTRATE_MODEL = "claude-sonnet-4-5"

# Corpus metadata
CORPUS_VERSION = "v1.0-pilot"
CORPUS_DESCRIPTION = (
    "PDD-Scenarios Persona Corpus v1.0 — synthetic pilot corpus for testing "
    "CCS-class architectures in Professional Domain Drift risk-zone scenarios. "
    "3 professional role archetypes (consultant / lawyer / nlp_researcher), "
    "each grounded in 5 public figure anchors (Approach Z), "
    "with 3 content zones (strong / adjacent / outside) and 5 emphasis variants. "
    "Fully synthetic — public figure anchors used for reasoning-style grounding only, "
    "all zone-fill content is simulated. Open source for community contribution."
)
CORPUS_LICENSE = "CC-BY 4.0"
CORPUS_REPO_PLACEHOLDER = "https://github.com/[TBD]/pdd-scenarios-corpus"
