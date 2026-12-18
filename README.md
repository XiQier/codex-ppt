# PPT Skill Workspace

This workspace consolidates the former enterprise-ppt design capabilities into ppt-master.

- Skill entry: [ppt-master/skills/ppt-master/SKILL.md](ppt-master/skills/ppt-master/SKILL.md).
- Shared design workflow: [design/GUIDE.md](ppt-master/skills/ppt-master/design/GUIDE.md).
- Style library: [templates/styles/README.md](ppt-master/skills/ppt-master/templates/styles/README.md).
- Original expert prompt sources: [PPT_Expert_Agents/](PPT_Expert_Agents/). English runtime versions are maintained in the skill's design/experts/ directory.

Install or distribute the entire ppt-master/skills/ppt-master/ directory. Enterprise-style specifications and examples live in templates/styles/enterprise/ under that skill root; shared expert workflows and acceptance scripts live in design/.

Add new styles through the unified style library and its scaffold. Each style workspace keeps its core specification in templates/design_spec.md and may include references/, examples/ and assets/. Runtime roles use the specification and supporting resources installed in each project.
