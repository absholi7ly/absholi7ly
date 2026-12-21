# ◈ Research Methodology — Protocol & Attribution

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
  <a href="./services.md">Services Charter</a>
</p>

---

### The Five-Stage Investigation Model

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/workflow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/workflow-light.svg" />
  <img alt="Five-stage vulnerability research pipeline: Surface, Isolate, Dissect, Verify, Engineer" src="../assets/workflow-light.svg" width="100%" />
</picture>

1. **01 · SURFACE — Target Mapping**
   Enumerate externally reachable entrypoints, runtime SAPIs, HTTP/TLS handlers, parser boundaries, uploaded file paths, and configuration knobs before forming assumptions.

2. **02 · ISOLATE — Source & Patch Diffing**
   Narrow directly to the responsible files, commit diffs, AST nodes, or configuration directives. Comparing vulnerable vs. patched tags (as documented in the [PHP2Shell monograph](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell)) prevents chasing unverified pre-release claims.

3. **03 · DISSECT — Invariant Analysis**
   Identify the exact assumption the software breaks:
   - *Control-flow interruption* (`longjmp()` / `zend_bailout()` leaving `RSHUTDOWN` or global pointers inconsistent).
   - *Split-loop validation desynchronization* (`validation()` skipping `UPLOAD_ERR_NO_FILE` while `process_field()` writes the file).
   - *Non-terminating error handlers* (`pods_error()` failing to halt execution on unauthorized actions).
   - *Parser boundary escapes* (unescaped `(`, `)`, `\` in PDF object streams; Windows reserved device names paired with `../`).
   - *Cross-context state reuse* (TLS 1.3 session resumption across Apache virtual hosts with separate CA roots).

4. **04 · VERIFY — Controlled Laboratory Proof**
   Reproduce inside isolated local environments — containers, dedicated virtual hosts, or side-by-side vulnerable vs. patched stacks (e.g., PHP `8.4.26` vs. `8.4.27` in Docker Compose). PoCs aim for the smallest reliable verification signal and clean up temporary files when feasible.

5. **05 · ENGINEER — Defensive Tooling & Mitigation**
   Convert research insight into practical defense: non-destructive exposure auditors ([`Php2shell-Scanner`](https://github.com/absholi7ly/Php2shell-Scanner)), local config verification flags (`--local-audit`), ranked mitigations, and concrete upgrade matrices.

---

### Attribution & Responsible Use Standards

- **Credit Where Due:** External researchers, threat-intelligence teams, and bug-bounty programs who originally disclosed a vulnerability are credited explicitly in both repository READMEs and the [Dossier Archive](./archive.md).
- **Accurate Project Status:** Prototypes, partial implementations, and write-ups are labeled as what they are — for example, noting that `ZeroHuntAI`'s `ai_model.py` currently uses a rule-based placeholder rather than a live LLM backend.
- **No Unverified Claims:** Only techniques, scripts, and reports directly supported by source code or documented laboratory reproduction are represented.
- **Authorized Scope Only:** Published PoCs and scanners exist strictly for education, defensive auditing, incident-response readiness, and explicitly authorized testing.

---

<p align="center">
  <a href="../README.md">← Return to Observatory</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="mailto:abdualhadi.khalifa96@gmail.com">Direct Email</a>
</p>
