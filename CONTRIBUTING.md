# Contributing to PDD-Scenarios Corpus

## Ways to contribute
- Add zone content samples to existing roles
- Propose new professional role archetypes
- Validate anchor reasoning-style extraction against public record
- Submit variants with different emphasis profiles

## Pull request process
1. Fork the repo
2. Add/modify files in the relevant role directory
3. Update `corpus_config.py` if adding new roles
4. Submit PR with clear description of changes

## Data format
- Zone fills: JSON, matching schema in existing `zone_a/`, `zone_b/`, `zone_c/` directories
- Spec variants: Markdown with YAML frontmatter (see `variants/` in any role)

## Notes
- All content must remain fully synthetic
- Public figure anchors are used for reasoning-style grounding only
- License: CC-BY 4.0 — attribution required for reuse
