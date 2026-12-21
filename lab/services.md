# ◈ Engagements & Services — Authorized Capabilities

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/signal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/signal-light.svg" />
  <img alt="" src="../assets/signal-light.svg" width="100%" />
</picture>

<p align="center">
  <a href="../README.md">← Return to Observatory</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="./archive.md">Dossier Archive</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="./methodology.md">Research Methodology</a>
</p>

---

### Engagement Charter

Every capability offered below maps directly to public technical research, reproducible proof-of-concept engineering, or defensive Python software already published in this account's repositories.

> **Authorization Requirement:** All assessments, proof-of-concept reproductions, and scanning activities are performed strictly under explicit written authorization and agreed target scope.

---

### S-01 · Vulnerability Research & Root-Cause Analysis
- **Focus:** Dissecting how complex software fails at parser, state-machine, runtime, or authorization boundaries — rather than stopping at surface scanner output.
- **Representative Work:** [PHP2Shell Engine Monograph](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell) · [jsPDF Object Injection](https://github.com/absholi7ly/jsPDF-Object-Injection) · [Apache `mod_ssl` TLS 1.3 Resumption](https://github.com/absholi7ly/CVE-2025-23048-POC).
- **Typical Deliverables:** Structured root-cause report, broken-invariant trace, affected version/SAPI matrix, and remediation verification notes.

### S-02 · Web Application Security Assessment
- **Focus:** Hands-on evaluation of upload pipelines, session and authentication logic, access-control enforcement (`403`/auth bypass patterns), metadata parsers, and filter/WAF evasion surfaces.
- **Representative Work:** [Elementor Pro Upload Desync PoC](https://github.com/absholi7ly/Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE) · [Pods Auth Check PoC](https://github.com/absholi7ly/PoC-Pods-Unauthenticated-Privilege-Escalation) · [403Ruaad](https://github.com/absholi7ly/403Ruaad) · [XSS Filter Bypass Corpus](https://github.com/absholi7ly/XSS-Payloads-for-Bypassing-Filters-and-Firewalls).
- **Typical Deliverables:** Reproducible finding briefs, HTTP request/response evidence, impact analysis, and developer-ready fix recommendations.

### S-03 · Exploit Analysis & Controlled PoC Development
- **Focus:** Building minimal, isolated lab reproductions to verify whether an advisory actually impacts a given configuration, build, or deployment architecture.
- **Representative Work:** [POC-CVE-2025-24813](https://github.com/absholi7ly/POC-CVE-2025-24813) · [CVE-2025-0282 Ivanti](https://github.com/absholi7ly/CVE-2025-0282-Ivanti-exploit) · [Node.js Windows Path Traversal](https://github.com/absholi7ly/CVE-2025-27210_NodeJS_Path_Traversal_Exploit) · [LiteSpeed Cache](https://github.com/absholi7ly/CVE-2024-44000-LiteSpeed-Cache).
- **Typical Deliverables:** Scoped verification script (Python), reproduction environment notes, cleanup behavior, and clear prerequisite conditions.

### S-04 · Python Security Tool Development
- **Focus:** Engineering practical, maintainable Python CLI utilities for defensive readiness audits, batch exposure checks, header/protocol probing, and parser testing.
- **Representative Work:** [Php2shell-Scanner](https://github.com/absholi7ly/Php2shell-Scanner) · [TomcatKiller-CVE-2025-31650](https://github.com/absholi7ly/TomcatKiller-CVE-2025-31650) · [MetaInjector](https://github.com/absholi7ly/MetaInjector) · [403Ruaad](https://github.com/absholi7ly/403Ruaad).
- **Typical Deliverables:** Well-structured CLI source code, configurable concurrency/timeout/proxy support, non-destructive probe modes, and `JSON` / `CSV` / `Markdown` reporting outputs.

### S-05 · Security Automation & Source Code Auditing
- **Focus:** Automating repeatable checks across local hosts, configs, and source repositories using AST parsing, rule matching, and environment audits.
- **Representative Work:** [ZeroHuntAI](https://github.com/absholi7ly/ZeroHuntAI) *(prototype with working AST/YAML rules & reporting)* · [`Php2shell-Scanner --local-audit`](https://github.com/absholi7ly/Php2shell-Scanner).
- **Typical Deliverables:** Custom rule sets, triage scripts, local configuration/binary inspection tools, and CI-friendly output formats.

### S-06 · Technical Security Research & Advisory Labs
- **Focus:** Translating high-severity disclosures into clear operational briefings, side-by-side vulnerable vs. patched labs, and prioritized mitigation checklists for engineering and SOC teams.
- **Representative Work:** [PHP2Shell 12-Section Analysis + Docker Compose Lab & DFIR Notes](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell).
- **Typical Deliverables:** Technical briefing document, containerized reproduction setup, exposure matrix, and post-patch verification checklist.

---

### Initiating an Inquiry

To discuss research collaboration, custom defensive tooling, or an authorized security engagement, send a brief scope summary to:

- **Email:** [`abdualhadi.khalifa96@gmail.com`](mailto:abdualhadi.khalifa96@gmail.com)
- **X / Twitter:** [`@absholi7ly`](https://x.com/absholi7ly)
- **LinkedIn:** [`in/absholi`](https://linkedin.com/in/absholi)

Include the target technology/context, objective (research write-up, defensive scanner, lab reproduction, or authorized assessment), desired timeline, and confirmation of scope authorization where applicable.

---

<p align="center">
  <a href="../README.md">← Return to Observatory</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="./archive.md">Dossier Archive</a>
</p>
