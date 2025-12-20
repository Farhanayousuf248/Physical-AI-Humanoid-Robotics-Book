# AI Learning for All - Plan

## 1. Scope and Dependencies

### In Scope
- Authoring 10+ chapters covering core AI concepts (ML, DL, NLP, CV)
- Each chapter includes real-life metaphors, step-by-step tasks, and accurate technical info
- Content in Urdu-English mix for accessibility
- Interactive code examples using Python and AI libraries
- Book structure with table of contents, index, and exercises

### Out of Scope
- Physical book publishing or printing
- Video tutorials or multimedia content
- Advanced research topics or cutting-edge AI
- Non-AI programming tutorials

### External Dependencies
- Python 3.8+ environment
- AI libraries: TensorFlow, PyTorch, scikit-learn, NLTK, OpenCV
- Jupyter Notebook for interactive examples
- Git for version control
- Markdown for content authoring
- Reviewers for content accuracy and accessibility

## 2. Key Decisions and Rationale

### Decision 1: Content Language - Urdu-English Mix
**Options Considered:**
- Pure English: Wider reach but less accessible locally
- Pure Urdu: Cultural relevance but limited technical resources
- Urdu-English Mix: Balances accessibility and technical accuracy

**Trade-offs:**
- Mix increases complexity in writing and reviewing
- Requires bilingual expertise
- May confuse some readers

**Rationale:** Aligns with constitution principle I. Enhances accessibility for Urdu-speaking learners while maintaining technical precision.

**Principles:** Measurable (reader feedback), Reversible (can translate later), Smallest viable change (start with mix).

### Decision 2: Book Format - Markdown with Jupyter Integration
**Options Considered:**
- Traditional word processor: Easy editing but poor code integration
- LaTeX: Professional output but steep learning curve
- Markdown + Jupyter: Simple, code-friendly, web-publishable

**Trade-offs:**
- Markdown less "book-like" than LaTeX
- Jupyter adds complexity for non-programmers

**Rationale:** Enables practical tasks with runnable code, aligns with step-by-step principle.

### Decision 3: Chapter Structure - Metaphor-Task-Explain Cycle
**Options Considered:**
- Theory-first: Traditional academic approach
- Task-first: Hands-on learning
- Metaphor-first: Conceptual understanding

**Trade-offs:**
- Metaphor-first may seem less rigorous
- Requires creative analogies for technical concepts

**Rationale:** Constitution principle II requires metaphors; principle III requires practical tasks.

## 3. Interfaces and API Contracts

### Public Interfaces
- Book content as Markdown files
- Code examples as Jupyter notebooks
- GitHub repository for distribution

### Versioning Strategy
- Semantic versioning (1.0.0 for initial release)
- Major version for new chapters, minor for content updates

### Error Handling
- Code examples include error handling and debugging tips
- Content includes "common mistakes" sections

## 4. Non-Functional Requirements and Budgets

### Performance
- Code examples run on standard laptops (4GB RAM, no GPU required)
- Book load time <5 seconds for web version

### Reliability
- Code examples tested on Windows/Linux/macOS
- Content accuracy verified by domain experts
- SLO: 99% of code examples functional

### Security
- No sensitive data handling
- Code examples use public datasets
- Review for potential biases in AI examples

### Cost
- Development: Free (open-source tools)
- Hosting: GitHub Pages (free)
- Review: Volunteer contributors

## 5. Data Management and Migration

### Source of Truth
- Git repository as single source of truth
- Content in Markdown files under `book/` directory

### Schema Evolution
- Markdown structure standardized
- Version control handles changes

### Migration
- No database migration needed
- Content updates via git commits

## 6. Operational Readiness

### Observability
- GitHub issues for feedback
- README with usage instructions
- Contribution guidelines

### Alerting
- GitHub notifications for PRs/issues
- Manual monitoring of code example functionality

### Runbooks
- Setup instructions in README
- Code testing procedure
- Content review checklist

### Deployment
- Automated build via GitHub Actions
- Web version deployed to GitHub Pages

### Feature Flags
- Branch-based feature development
- Draft chapters flagged as "in progress"

## 7. Risk Analysis and Mitigation

### Top 3 Risks
1. **Technical Accuracy Decay**: AI field evolves rapidly
   - Mitigation: Regular content reviews, version updates
   - Blast radius: Reader confusion
   - Kill switch: Deprecation notices

2. **Code Example Failures**: Libraries change breaking examples
   - Mitigation: Pinned library versions, CI testing
   - Blast radius: Broken learning experience
   - Kill switch: Disable broken sections

3. **Accessibility Issues**: Urdu-English mix may not suit all readers
   - Mitigation: User feedback collection, alternative versions
   - Blast radius: Limited audience
   - Kill switch: Provide English-only option

## 8. Evaluation and Validation

### Definition of Done
- All chapters drafted and reviewed
- Code examples tested and working
- Content accuracy verified
- Accessibility feedback collected

### Output Validation
- Automated tests for code functionality
- Manual reviews for content quality
- User testing for accessibility

## 9. Architectural Decision Record

📋 Architectural decision detected: Urdu-English content mix for accessibility — Document reasoning and tradeoffs? Run `/sp.adr content-language-mix`