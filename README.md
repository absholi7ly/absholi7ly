<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Abdualhadi Khalifa — Cybersecurity Researcher, Vulnerability & Exploit Analysis, Python Security Tooling (@absholi7ly, Libya)" src="./assets/hero-light.svg" width="100%" />
</picture>

<p align="center">
  <a href="#identity"><strong>Identity</strong></a> &nbsp;·&nbsp;
  <a href="#latest"><strong>Latest Works</strong></a> &nbsp;·&nbsp;
  <a href="#selected"><strong>Selected Research</strong></a> &nbsp;·&nbsp;
  <a href="#notes"><strong>Field Notes</strong></a> &nbsp;·&nbsp;
  <a href="#services"><strong>Services</strong></a> &nbsp;·&nbsp;
  <a href="#archive"><strong>Archive</strong></a> &nbsp;·&nbsp;
  <a href="#contact"><strong>Contact</strong></a>
</p>

<a name="identity"></a>

> **Independent cybersecurity researcher based in Libya.** My work focuses on finding where complex systems break their own assumptions — from Zend engine internals and HTTP/TLS parsers to web application logic — then turning those findings into reproducible PoCs, clear technical analyses, and non-destructive Python auditing tools.

<p align="center">
  <kbd>Vulnerability Research</kbd>&nbsp;
  <kbd>Exploit Analysis</kbd>&nbsp;
  <kbd>Web App Security</kbd>&nbsp;
  <kbd>Python Tooling</kbd>&nbsp;
  <kbd>Patch Diffing</kbd>&nbsp;
  <kbd>Defensive Auditing</kbd>&nbsp;
  <kbd>Open for Authorized Work</kbd>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/workflow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/workflow-light.svg" />
  <img alt="Five-stage research pipeline: 01 Surface, 02 Isolate, 03 Dissect, 04 Verify, 05 Engineer" src="./assets/workflow-light.svg" width="100%" />
</picture>

---

<a name="latest"></a>

### ◈ Latest Repositories & Completed Works

<!-- RECENT-TABLE:START -->
| Repository | Focus | Status | Updated |
| :--- | :--- | :---: | :---: |
| [**PHP2Shell Deep Technical Report**](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell)<br><sub>12-section Zend patch diff (`CVE-2026-109618` / `19`), SAPI risk matrix & Docker lab</sub> | Monograph · Report | `Published` | `2026-10-22` |
| [**Php2shell-Scanner**](https://github.com/absholi7ly/Php2shell-Scanner)<br><sub>Non-destructive SOC/CERT exposure auditor & local `php.ini` readiness check</sub> | Python · Defensive | `Release v1.0` | `2026-10-22` |
| [**Pods PrivEsc PoC**](https://github.com/absholi7ly/PoC-Pods-Unauthenticated-Privilege-Escalation)<br><sub>Async `aiohttp` PoC for non-terminating `pods_error()` handling *(credit: Wordfence)*</sub> | Python · `CVE-2026-19598` | `PoC Published` | `2026-08-25` |
| [**Elementor Pro Upload RCE PoC**](https://github.com/absholi7ly/Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE)<br><sub>Dual-loop `UPLOAD_ERR_NO_FILE` validation bypass *(credit: Tin Pham / Patchstack)*</sub> | Python · `CVE-2026-32475` | `PoC Published` | `2026-08-21` |
| [**jsPDF Object Injection**](https://github.com/absholi7ly/jsPDF-Object-Injection)<br><sub>Unescaped PDF string delimiters in `addJS()` enabling AcroJS escape (`< 4.2.0`)</sub> | Write-up · `CVE-2026-25755` | `Advisory` | `2026-02-24` |
| [**FortiCloud SSO Auth Bypass**](https://github.com/absholi7ly/CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass)<br><sub>SSO token bypass mechanics & affected FortiOS / FortiManager / FortiAnalyzer builds</sub> | Write-up · `CVE-2026-24858` | `Advisory` | `2026-01-30` |

<sub>Auto-synced from public original repositories (forks excluded) · Last sync: `2026-12-24`</sub>
<!-- RECENT-TABLE:END -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/signal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/signal-light.svg" />
  <img alt="" src="./assets/signal-light.svg" width="100%" />
</picture>

<a name="selected"></a>

### ◈ Selected Research & Engineering

<table>
  <tr>
    <td width="50%" valign="top">
      <sub><code>01 · ENGINE INTERNALS &amp; DEFENSE · OCT 2026</code></sub><br>
      <strong>PHP2Shell Analysis &amp; Exposure Auditor</strong><br>
      <code>CVE-2026-109618</code> · <code>CVE-2026-109619</code><br><br>
      Examines how PHP OOM <code>longjmp()</code> bailouts leave <code>RSHUTDOWN</code> memory uninitialized or persist dangling <code>EG</code>/<code>PS</code> pointers across reused workers — paired with a zero-exploit Python scanner featuring passive fingerprinting, benign multipart checks, <code>--local-audit</code>, and JSON/CSV/Markdown output.<br><br>
      ▸ <a href="https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell"><strong>Deep Technical Report ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/absholi7ly/Php2shell-Scanner"><strong>Php2shell-Scanner ↗</strong></a>
    </td>
    <td width="50%" valign="top">
      <sub><code>02 · SOURCE SECURITY ENGINEERING · MAY 2025</code></sub><br>
      <strong>ZeroHuntAI — Source Code Scanner</strong><br>
      <code>Python</code> · <code>AST</code> · <code>YAML Rules</code> · <code>Active Prototype</code><br><br>
      Modular scanner ingesting local folders or GitHub URLs to surface risky sinks, hardcoded secrets, and data/control paths with CLI and Flask call-graph reporting.<br>
      <em>Honesty note:</em> core AST, YAML rule matching, and reporting modules are built; <code>scanner/ai_model.py</code> is currently a rule-based placeholder awaiting live LLM integration.<br><br>
      ▸ <a href="https://github.com/absholi7ly/ZeroHuntAI"><strong>ZeroHuntAI Repository ↗</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <sub><code>03 · SERVER &amp; PROTOCOL RESEARCH · MAR–APR 2025</code></sub><br>
      <strong>Apache Tomcat Vulnerability Pair</strong><br>
      <code>CVE-2025-24813</code> · <code>CVE-2025-31650</code><br><br>
      Two focused Python tools covering distinct server surfaces: automated testing for HTTP <code>PUT</code> serialized session upload deserialization (with temp-file cleanup), and <strong>TomcatKiller</strong> detecting HTTP/2 invalid priority-header memory-leak DoS conditions across Tomcat <code>10.1.10–10.1.39</code>.<br><br>
      ▸ <a href="https://github.com/absholi7ly/POC-CVE-2025-24813"><strong>POC-CVE-2025-24813 ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/absholi7ly/TomcatKiller-CVE-2025-31650"><strong>TomcatKiller ↗</strong></a>
    </td>
    <td width="50%" valign="top">
      <sub><code>04 · WEB EXPLOIT POCS &amp; UTILITIES · 2024–2026</code></sub><br>
      <strong>Web Logic, Metadata &amp; Access Tooling</strong><br>
      <code>Python</code> · <code>aiohttp</code> · <code>Pillow / piexif</code> · <code>HTTP</code><br><br>
      Reproducible PoCs for <a href="https://github.com/absholi7ly/Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE">Elementor Pro</a> (<code>CVE-2026-32475</code>, credit: Tin Pham / Patchstack) and <a href="https://github.com/absholi7ly/PoC-Pods-Unauthenticated-Privilege-Escalation">Pods</a> (<code>CVE-2026-19598</code>, credit: Wordfence), alongside original Python utilities <a href="https://github.com/absholi7ly/MetaInjector">MetaInjector</a> (JPEG/PNG/SVG metadata payload testing) and <a href="https://github.com/absholi7ly/403Ruaad">403Ruaad</a> (HTTP 403 bypass probing).
    </td>
  </tr>
</table>

<a name="notes"></a>

### ◈ Field Notes — Dissected Invariants & Trajectory

<details>
<summary><strong>▸ Expand 4 root-cause patterns analyzed in public repositories</strong> (real code &amp; lifecycle mechanisms)</summary>

<br>

**1. PHP2Shell (`CVE-2026-109618` / `CVE-2026-109619`) — Non-local `longjmp()` abort mid-initialization**
```text
Request N:   RINIT → rfc1867 / session (partial init) → OOM → zend_bailout() [longjmp] → RSHUTDOWN reads invalid state
Request N+1: Same worker reuses process globals (EG / PS) → dereferences stale pointer freed during Request N teardown
Defense:     Fallible allocations in early parse paths + unconditional global reset + patch (8.2.35+ / 8.3.36+ / 8.4.27+ / 8.5.12+)
```

**2. Elementor Pro (`CVE-2026-32475`) — Split-loop validation desynchronization**
```text
multipart[]: [0] empty UPLOAD_ERR_NO_FILE  |  [1] payload.php
Loop 1 (validation()):     hits empty entry → returns early (skips validating entry [1])
Loop 2 (process_field()):  ignores empty entry → moves entry [1] to wp-content/uploads/elementor/forms/<uniqid>.php
Defense:                   Validate and move inside one unified loop; disable PHP execution in upload directories
```

**3. jsPDF (`CVE-2026-25755`) — Unescaped PDF string context in `addJS()`**
```javascript
// Vulnerable pattern (pre-4.2.0): raw concatenation breaks out of /JS (...)
function addJS(javascript) {
    this.internal.write("/JS (" + javascript + ")");
}
// Escape "(", ")", and "\" — and upgrade to jsPDF >= 4.2.0
```

**4. Pods (`CVE-2026-19598`) — Non-terminating authorization error path**
```text
admin-ajax.php → permission check fails → pods_error() reports failure without exiting → privileged branch executes anyway
Defense:         Immediately return / exit / throw on authorization failure; centralize capability enforcement
```

</details>

| Period | Primary Focus | Representative Artifacts |
| :---: | :--- | :--- |
| **2024** | Web access controls, filter evasion & initial CVE PoCs | [`403Ruaad`](https://github.com/absholi7ly/403Ruaad) · [`MetaInjector`](https://github.com/absholi7ly/MetaInjector) · [`XSS Corpus`](https://github.com/absholi7ly/XSS-Payloads-for-Bypassing-Filters-and-Firewalls) · `GHES` · `LiteSpeed` · `FreeRDP` |
| **2025** | Server protocols, TLS resumption, Windows paths & AST scanning | [`Tomcat 24813`](https://github.com/absholi7ly/POC-CVE-2025-24813) · [`TomcatKiller`](https://github.com/absholi7ly/TomcatKiller-CVE-2025-31650) · [`mod_ssl TLS 1.3`](https://github.com/absholi7ly/CVE-2025-23048-POC) · [`Node.js`](https://github.com/absholi7ly/CVE-2025-27210_NodeJS_Path_Traversal_Exploit) · [`ZeroHuntAI`](https://github.com/absholi7ly/ZeroHuntAI) |
| **2026** | Zend engine internals, patch diffing & non-destructive defense | [`PHP2Shell Monograph`](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell) · [`Php2shell-Scanner`](https://github.com/absholi7ly/Php2shell-Scanner) · [`Elementor Pro`](https://github.com/absholi7ly/Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE) · [`Pods`](https://github.com/absholi7ly/PoC-Pods-Unauthenticated-Privilege-Escalation) · [`jsPDF`](https://github.com/absholi7ly/jsPDF-Object-Injection) |

<sub><strong>Core Domains:</strong> PHP/Zend · Apache Tomcat · Node.js · WordPress &nbsp;|&nbsp; HTTP/2 · TLS 1.3 · RFC 1867 · SAML · OpenWire &nbsp;|&nbsp; Python · AST/YAML · aiohttp · Docker Labs</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/signal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/signal-light.svg" />
  <img alt="" src="./assets/signal-light.svg" width="100%" />
</picture>

<a name="services"></a>

### ◈ Engagements & Services

<sub>Capabilities grounded strictly in public repositories. All testing and PoC work requires explicit written authorization and agreed scope. → <a href="./lab/services.md"><strong>Full Engagement Charter</strong></a></sub>

<table>
  <tr>
    <td width="33.3%" valign="top">
      <strong><code>S-01</code> Vulnerability Research</strong><br>
      Root-cause dissection, patch diffing, invariant mapping &amp; technical reports.<br>
      <sub><em>Ref:</em> PHP2Shell · jsPDF · mod_ssl</sub>
    </td>
    <td width="33.3%" valign="top">
      <strong><code>S-02</code> Web App Assessment</strong><br>
      Upload pipelines, auth/session logic, access controls &amp; WAF evasion review.<br>
      <sub><em>Ref:</em> Elementor · Pods · 403Ruaad</sub>
    </td>
    <td width="33.3%" valign="top">
      <strong><code>S-03</code> Exploit &amp; PoC Lab Work</strong><br>
      Isolated reproductions validating real exposure inside scoped environments.<br>
      <sub><em>Ref:</em> Tomcat · Ivanti · Node.js</sub>
    </td>
  </tr>
  <tr>
    <td width="33.3%" valign="top">
      <strong><code>S-04</code> Python Security Tooling</strong><br>
      CLI scanners, multi-threaded exposure auditors &amp; JSON/CSV/MD exports.<br>
      <sub><em>Ref:</em> Php2shell-Scanner · MetaInjector</sub>
    </td>
    <td width="33.3%" valign="top">
      <strong><code>S-05</code> Automation &amp; Code Audit</strong><br>
      AST &amp; YAML rule scans, local binary/INI audits &amp; triage helpers.<br>
      <sub><em>Ref:</em> ZeroHuntAI · <code>--local-audit</code></sub>
    </td>
    <td width="33.3%" valign="top">
      <strong><code>S-06</code> Advisory &amp; Test Labs</strong><br>
      SAPI exposure matrices, Docker Compose labs &amp; remediation checklists.<br>
      <sub><em>Ref:</em> 12-section report · DFIR notes</sub>
    </td>
  </tr>
</table>

<a name="archive"></a>

### ◈ Extended Archive Vault

<details>
<summary><strong><code>VAULT A</code></strong> · Identity, TLS &amp; Enterprise Edge Advisories — <em>FortiCloud SSO · Apache mod_ssl · Ivanti · GHES</em></summary>

| Identifier | Repository | Mechanism / Scope | Type |
| :--- | :--- | :--- | :--- |
| `CVE-2026-24858` | [FortiCloud-SSO-Authentication-Bypass](https://github.com/absholi7ly/CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass) | FortiCloud SSO token bypass across FortiOS, FortiManager & FortiAnalyzer builds | Advisory · Jan 2026 |
| `CVE-2025-23048` | [CVE-2025-23048-POC](https://github.com/absholi7ly/CVE-2025-23048-POC) | Apache `mod_ssl` TLS 1.3 session-resumption client-cert bypass (`2.4.35–2.4.62`) | Lab Repro · Oct 2025 |
| `CVE-2025-0282` | [CVE-2025-0282-Ivanti-exploit](https://github.com/absholi7ly/CVE-2025-0282-Ivanti-exploit) | Ivanti Connect Secure buffer overflow remote execution lab script | Python PoC · Jan 2025 |
| `CVE-2024-4985` | [Bypass-authentication-GitHub-Enterprise-Server](https://github.com/absholi7ly/Bypass-authentication-GitHub-Enterprise-Server) | SAML assertion validation bypass note affecting GHES `< 3.13.0` | Write-up · May 2024 |

</details>

<details>
<summary><strong><code>VAULT B</code></strong> · Client-Side, File Parsing &amp; Runtime Research — <em>jsPDF · Node.js · WinRAR · LiteSpeed · Telegram</em></summary>

| Identifier | Repository | Mechanism / Scope | Type |
| :--- | :--- | :--- | :--- |
| `CVE-2026-25755` | [jsPDF-Object-Injection](https://github.com/absholi7ly/jsPDF-Object-Injection) | Unescaped `(`, `)`, `\` in `addJS()` enabling PDF object injection (`< 4.2.0`) | Write-up · Feb 2026 |
| `CVE-2025-27210` | [NodeJS_Path_Traversal_Exploit](https://github.com/absholi7ly/CVE-2025-27210_NodeJS_Path_Traversal_Exploit) | Windows reserved device names (`AUX`, `CON`, `NUL`) + `../` *(credit: `@theoblivionsage`)* | Python PoC · Jul 2025 |
| `CVE-2025-6218` | [WinRAR-Directory-Traversal-RCE](https://github.com/absholi7ly/CVE-2025-6218-WinRAR-Directory-Traversal-RCE) | Crafted `.rar` archive extraction traversal outside target folder (`<= 7.11`) | Note & PoC · Jul 2025 |
| `CVE-2024-44000` | [CVE-2024-44000-LiteSpeed-Cache](https://github.com/absholi7ly/CVE-2024-44000-LiteSpeed-Cache) | Session cookie extraction from exposed LiteSpeed Cache `debug.log` | Python PoC · Sep 2024 |
| `CVE-2024-7014` | [PoC-for-CVE-2024-7014-Exploit](https://github.com/absholi7ly/PoC-for-CVE-2024-7014-Exploit) | Telegram Android (`<= 10.14.4`) "EvilVideo" disguised media reproduction | Lab PoC · Mar 2025 |

</details>

<details>
<summary><strong><code>VAULT C</code></strong> · Additional Lab Scripts &amp; Reference Corpora — <em>XSS Corpus · ActiveMQ · NiFi · OttoKit · FreeRDP</em></summary>

| Identifier | Repository | Mechanism / Scope | Type |
| :--- | :--- | :--- | :--- |
| `CORPUS` | [XSS-Payloads-for-Bypassing-Filters-and-Firewalls](https://github.com/absholi7ly/XSS-Payloads-for-Bypassing-Filters-and-Firewalls) | 100 encoded, tag-nested, event-handler, and hybrid XSS bypass payloads | Corpus · Sep 2024 |
| `TOOLKIT` | [Vulnerability-detection-functions](https://github.com/absholi7ly/Vulnerability-detection-functions) | Early Python helper functions targeting web XSS detection | Toolkit · May 2024 |
| `CVE-2025-27533` | [Apache-ActiveMQ](https://github.com/absholi7ly/CVE-2025-27533-Exploit-for-Apache-ActiveMQ) | OpenWire packet generator testing JVM heap exhaustion DoS (`61616`) | Python PoC · May 2025 |
| `CVE-2024-56512` | [Apache-NiFi-Exploit](https://github.com/absholi7ly/CVE-2024-56512-Apache-NiFi-Exploit) | Unauthorized API access testing for improperly secured Apache NiFi | Python PoC · Jan 2025 |
| `CVE-2025-27007` | [OttoKit-exploit](https://github.com/absholi7ly/CVE-2025-27007-OttoKit-exploit) | Unauthenticated privilege escalation notes in OttoKit (SureTriggers) | Write-up · May 2025 |
| `CVE-2024-57040` | [Poc-CVE-2024-57040](https://github.com/absholi7ly/Poc-CVE-2024-57040) | Hardcoded root credential check for TP-Link TL-WR845N firmware | Python PoC · Mar 2025 |
| `CVE-2024-32459` | [FreeRDP-Out-of-Bounds-Read](https://github.com/absholi7ly/FreeRDP-Out-of-Bounds-Read-CVE-2024-32459-) | Out-of-bounds read research for FreeRDP (`< 3.5.0` / `< 2.11.6`) | Python PoC · May 2024 |
| `CVE-2024-30056` | [Microsoft-Edge-Information-Disclosure](https://github.com/absholi7ly/Microsoft-Edge-Information-Disclosure) | Information disclosure note for Chromium-based Microsoft Edge | Note · May 2024 |

</details>

<sub>→ <a href="./lab/archive.md"><strong>Complete 31-Artifact Dossier Archive</strong></a> &nbsp;·&nbsp; <a href="./lab/methodology.md"><strong>Methodology &amp; Attribution Standards</strong></a></sub>

---

<a name="contact"></a>

### ◈ Open Channel

For research collaboration, custom defensive Python tooling, or authorized security assessments:

- **Direct Email:** [`abdualhadi.khalifa96@gmail.com`](mailto:abdualhadi.khalifa96@gmail.com)
- **Channels:** [X (`@absholi7ly`)](https://x.com/absholi7ly) · [LinkedIn](https://linkedin.com/in/absholi) · [Medium](https://medium.com/@libyaazy) · [Stack Overflow](https://stackoverflow.com/users/15781725) · [Instagram](https://instagram.com/absholi7ly) · [Facebook](https://fb.com/absholi.3)

<sub>Published strictly for education, defensive readiness, and authorized security testing. Third-party vulnerability discoveries remain credited to their original researchers.</sub>
