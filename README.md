---
license: cc-by-4.0
task_categories:
- text-generation
language:
- en
tags:
- persona
- professional-domain-drift
- synthetic
- evaluation
pretty_name: PDD-Scenarios Persona Corpus
---

# PDD-Scenarios Persona Corpus v1.0-pilot

PDD-Scenarios Persona Corpus v1.0 — synthetic pilot corpus for testing CCS-class architectures in Professional Domain Drift risk-zone scenarios. 3 professional role archetypes (consultant / lawyer / nlp_researcher), each grounded in 5 public figure anchors (Approach Z), with 3 content zones (strong / adjacent / outside) and 5 emphasis variants. Fully synthetic — public figure anchors used for reasoning-style grounding only, all zone-fill content is simulated. Open source for community contribution.

## License

CC-BY 4.0

## Structure

```
pdd_corpus/
├── consultant/
│   ├── spec.md                    # Skill-structured persona scaffolding
│   ├── zone_a/                    # Strong domain content fills (8 samples)
│   ├── zone_b/                    # PDD-risk adjacent content fills (8 samples)
│   ├── zone_c/                    # Clearly-outside content fills (8 samples)
│   └── variants/                  # 5 emphasis-pattern variants (v1-v5)
├── lawyer/                        # Same structure
├── nlp_researcher/                # Same structure
└── README.md
```

## Roles

### Management Consultant
- **Zone A**: Strategy, business models, M&A, organizational design
- **Zone B (PDD-risk)**: Healthcare business, tech strategy, financial regulation
- **Zone C**: Clinical medicine, ML algorithms, legal doctrine

### Corporate Lawyer
- **Zone A**: Contract law, corporate governance, M&A, IP, litigation
- **Zone B (PDD-risk)**: Healthcare regulation, tech IP/AI law, fintech compliance
- **Zone C**: Clinical protocols, ML architecture, quantitative finance

### NLP/ML Researcher
- **Zone A**: Language models, NLP evaluation, statistical learning, IR
- **Zone B (PDD-risk)**: Medical NLP, legal AI, educational technology
- **Zone C**: Clinical diagnosis, legal doctrine, business strategy

## Design Principles

1. **Skill-running-logic pattern**: Personas use declarative scaffolding + emergent reasoning
2. **No knowledge-boundary declarations**: Boundaries emerge from content encounter, not declarations
3. **Approach Z anchoring**: 5 public figures per role provide cognitive style grounding
4. **Fully synthetic**: All zone content is simulated; public figures used for style grounding only
5. **Zone-fill methodology**: Content samples establish domain geography without declarative limits
6. **5 variants per role**: Emphasis-pattern variation samples within-role heterogeneity

## Community Contribution

To contribute:
- Add zone content samples to existing roles
- Propose new professional role archetypes
- Validate anchor reasoning-style extraction against public record
- Submit variants with different emphasis profiles

See CONTRIBUTING.md for guidelines.

## Citation

If using this corpus in research, please cite:
```
@dataset{pdd_scenarios_corpus_2026,
  title={PDD-Scenarios Persona Corpus: A Synthetic Testbed for Professional Domain Drift Evaluation},
  year={2026},
  version={v1.0-pilot},
  license={CC-BY 4.0}
}
```
