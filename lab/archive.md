# ◈ Dossier Archive — Curated Repositories (2024–2026)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/signal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/signal-light.svg" />
  <img alt="" src="../assets/signal-light.svg" width="100%" />
</picture>

<p align="center">
  <a href="../README.md">← Return to Observatory</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="./services.md">Services Charter</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="./methodology.md">Research Methodology</a>
</p>

---

### Curated Research & Engineering Archive

A structured catalog of original technical reports, defensive auditors, reproducible Proofs of Concept, and security utilities published under [`@absholi7ly`](https://github.com/absholi7ly). Third-party forks and mirrored archives are excluded here so every listed entry represents authored documentation, analysis, or code.

> **Attribution & Scope Note:** Proof-of-concept and advisory repositories analyze public CVEs and security issues for authorized testing, lab reproduction, and defensive understanding. Original vulnerability discoverers are explicitly credited where noted in each repository.

---

### I. Engine Internals & Defensive Auditing

| Artifact | Focus | Classification & Status | Summary |
| :--- | :--- | :--- | :--- |
| **[Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell](https://github.com/absholi7ly/Deep-Technical-Report-CVE-2026-109618-CVE-2026-109619-PHP2Shell)** | PHP Zend Engine / `rfc1867` / `session` | Research Monograph · Published Oct 2026 | 12-section technical study dissecting `zend_bailout()`/`longjmp()` OOM corruption, cross-request stale global pointers (`EG`/`PS`), Zend patch diffing, SAPI risk hierarchy (`mod_php` / FrankenPHP vs. PHP-FPM / LSAPI), isolated Docker Compose lab (`8.4.26` vs. `8.4.27`), and DFIR/mitigation steps. |
| **[Php2shell-Scanner](https://github.com/absholi7ly/Php2shell-Scanner)** | PHP2Shell Exposure & Readiness | Defensive Python Tool (`v1.0.0`) · Oct 2026 | Non-destructive scanner for SOC / CERT / DevOps teams. Performs passive header/version fingerprinting, optional benign single-field RFC 1867 multipart policy checks, `--local-audit` binary/`php.ini` inspection, multi-threaded batch scanning, proxy support, and JSON/CSV/Markdown reporting. Contains no exploit payloads. |

---

### II. Source Analysis & Security Engineering

| Artifact | Focus | Classification & Status | Summary |
| :--- | :--- | :--- | :--- |
| **[ZeroHuntAI](https://github.com/absholi7ly/ZeroHuntAI)** | Multi-Language Source Security | Active Prototype (Python) · May 2025 | Modular scanner supporting local folders and GitHub URLs with AST parsing, YAML rule definitions (`custom_rules.yaml`), dataflow/control-flow/dependency modules, CLI & Flask reporting, and HTML call-graph output. *Note:* `scanner/ai_model.py` is currently a rule-based placeholder awaiting LLM integration. |
| **[MetaInjector](https://github.com/absholi7ly/MetaInjector)** | Image Metadata Security Testing | Python Utility · Sep 2024 | Injects raw, Base64, or URL-encoded test payloads (XSS, SQLi, CMDi, RCE, LFI/RFI) into JPEG, PNG, and SVG metadata via Pillow, `piexif`, and `ElementTree`, displaying metadata before and after modification. |
| **[403Ruaad](https://github.com/absholi7ly/403Ruaad)** | HTTP 403 Access-Control Testing | Python Utility · May 2024 | Evaluates `403 Forbidden` responses through URL encoding, dot and double-slash manipulation, header overrides (`X-Original-URL`, `User-Agent`), alternate HTTP verbs, request splitting, and response diffing. |
| **[Vulnerability-detection-functions](https://github.com/absholi7ly/Vulnerability-detection-functions)** | Modular Web Detection Helpers | Early Toolkit (Python) · May 2024 | Early collection of reusable Python functions focused primarily on detecting XSS vectors in web links and building web-testing helpers. |

---

### III. Server, Infrastructure & TLS Research

| Artifact | Identifier / Target | Classification & Status | Summary |
| :--- | :--- | :--- | :--- |
| **[CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass](https://github.com/absholi7ly/CVE-2026-24858-FortiCloud-SSO-Authentication-Bypass)** | `CVE-2026-24858` · FortiOS / FMG / FAZ | Advisory & Firmware Matrix · Jan 2026 | Technical dossier documenting FortiCloud SSO authentication bypass mechanics, vulnerable/patched build matrix, and PoC workflow. |
| **[CVE-2025-23048-POC](https://github.com/absholi7ly/CVE-2025-23048-POC)** | `CVE-2025-23048` · Apache `mod_ssl` | Lab Reproduction · Oct 2025 | Configuration guide and reproduction of TLS 1.3 session-resumption client-certificate bypass across virtual hosts using distinct `SSLCACertificateFile` directives (Apache `2.4.35–2.4.62`). |
| **[TomcatKiller-CVE-2025-31650](https://github.com/absholi7ly/TomcatKiller-CVE-2025-31650)** | `CVE-2025-31650` · Apache Tomcat | Detection Tool (Python) · Apr 2025 | Detects invalid HTTP/2 priority-header memory-leak DoS conditions (`OutOfMemoryError`) affecting Tomcat `10.1.10–10.1.39`. |
| **[POC-CVE-2025-24813](https://github.com/absholi7ly/POC-CVE-2025-24813)** | `CVE-2025-24813` · Apache Tomcat | Automated PoC (Python) · Mar 2025 | Checks HTTP `PUT` writability, uploads a serialized session payload, triggers deserialization via session access, reports status, and removes temporary payload files. |
| **[CVE-2025-27533-Exploit-for-Apache-ActiveMQ](https://github.com/absholi7ly/CVE-2025-27533-Exploit-for-Apache-ActiveMQ)** | `CVE-2025-27533` · Apache ActiveMQ | Lab PoC (Python) · May 2025 | OpenWire packet generator testing JVM heap exhaustion DoS behavior against port `61616`. |
| **[CVE-2025-0282-Ivanti-exploit](https://github.com/absholi7ly/CVE-2025-0282-Ivanti-exploit)** | `CVE-2025-0282` · Ivanti Connect Secure | PoC Script (Python) · Jan 2025 | Exploit PoC targeting the Ivanti Connect Secure buffer overflow remote execution issue. |
| **[CVE-2024-56512-Apache-NiFi-Exploit](https://github.com/absholi7ly/CVE-2024-56512-Apache-NiFi-Exploit)** | `CVE-2024-56512` · Apache NiFi | PoC Tool (Python) · Jan 2025 | Demonstrates unauthorized API access exposure in improperly secured Apache NiFi deployments. |
| **[Bypass-authentication-GitHub-Enterprise-Server](https://github.com/absholi7ly/Bypass-authentication-GitHub-Enterprise-Server)** | `CVE-2024-4985` · GHES `< 3.13.0` | Technical Write-up · May 2024 | Analysis of SAML assertion signature validation bypass behavior in GitHub Enterprise Server prior to `3.13.0`. |
| **[-CVE-2024-21683-RCE-in-Confluence-Data-Center-and-Server](https://github.com/absholi7ly/-CVE-2024-21683-RCE-in-Confluence-Data-Center-and-Server)** | `CVE-2024-21683` · Confluence | Technical Note · May 2024 | Overview and reproduction notes covering RCE exposure in Confluence Data Center and Server. |
| **[-CrushFTP-11.1.0---Directory-Traversal](https://github.com/absholi7ly/-CrushFTP-11.1.0---Directory-Traversal)** | CrushFTP `< 10.7.1` / `< 11.1.0` | PoC Script (Python) · May 2024 | Investigates VFS sandbox traversal and server-side template injection in affected CrushFTP releases. |
| **[Cisco-Firepower-Management-Center-Exploit](https://github.com/absholi7ly/Cisco-Firepower-Management-Center-Exploit)** | Cisco FMC | PoC Script (Python) · May 2024 | Python lab script published for Cisco Firepower Management Center testing. |
| **[Poc-CVE-2024-57040](https://github.com/absholi7ly/Poc-CVE-2024-57040)** | `CVE-2024-57040` · TP-Link TL-WR845N | PoC Script (Python) · Mar 2025 | Documents and tests hardcoded root account credentials in affected router firmware. |

---

### IV. Web Applications, Plugins & Client-Side Parsing

| Artifact | Identifier / Target | Classification & Status | Summary |
| :--- | :--- | :--- | :--- |
| **[PoC-Pods-Unauthenticated-Privilege-Escalation](https://github.com/absholi7ly/PoC-Pods-Unauthenticated-Privilege-Escalation)** | `CVE-2026-19598` · WordPress Pods `<= 3.3.9` | Async Python PoC · Aug 2026 | Uses `aiohttp` to reproduce unauthenticated account takeover via non-terminating `pods_error()` handling in `admin-ajax.php`. *Vulnerability credit: Wordfence Threat Intelligence.* |
| **[Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE](https://github.com/absholi7ly/Elementor-Pro-Unauthenticated-Arbitrary-File-Upload-to-RCE)** | `CVE-2026-32475` · Elementor Pro `<= 4.2.1` | Python PoC & Analysis · Aug 2026 | Demonstrates validation-vs-processing loop desync on `UPLOAD_ERR_NO_FILE` in multipart form submissions leading to arbitrary `.php` placement. *Vulnerability credit: Tin Pham (TF1T) via Patchstack.* |
| **[jsPDF-Object-Injection](https://github.com/absholi7ly/jsPDF-Object-Injection)** | `CVE-2026-25755` · jsPDF `< 4.2.0` | Root-Cause Write-up · Feb 2026 | Examines unescaped `(`, `)`, and `\` inside `addJS()` enabling PDF object injection and AcroJS sandbox escape. |
| **[CVE-2025-27210_NodeJS_Path_Traversal_Exploit](https://github.com/absholi7ly/CVE-2025-27210_NodeJS_Path_Traversal_Exploit)** | `CVE-2025-27210` · Node.js (Windows) | PoC Script (Python) · Jul 2025 | Tests path traversal combining Windows reserved device names (`AUX`, `CON`, `NUL`) with `../` sequences. *Vulnerability credit: `@theoblivionsage`.* |
| **[CVE-2025-6218-WinRAR-Directory-Traversal-RCE](https://github.com/absholi7ly/CVE-2025-6218-WinRAR-Directory-Traversal-RCE)** | `CVE-2025-6218` · WinRAR `<= 7.11` | Research Note & Visual PoC · Jul 2025 | Documents archive extraction traversal paths outside target directories and associated Windows Startup placement risk. |
| **[CVE-2025-27007-OttoKit-exploit](https://github.com/absholi7ly/CVE-2025-27007-OttoKit-exploit)** | `CVE-2025-27007` · OttoKit (SureTriggers) | Technical Write-up · May 2025 | Covers unauthenticated privilege escalation mechanics in the OttoKit WordPress plugin. |
| **[PoC-for-CVE-2024-7014-Exploit](https://github.com/absholi7ly/PoC-for-CVE-2024-7014-Exploit)** | `CVE-2024-7014` · Telegram Android `<= 10.14.4` | Lab PoC (Python) · Mar 2025 | Reproduces the "EvilVideo" disguised media handling issue via Telegram Bot API for lab demonstration. |
| **[CVE-2024-44000-LiteSpeed-Cache](https://github.com/absholi7ly/CVE-2024-44000-LiteSpeed-Cache)** | `CVE-2024-44000` · LiteSpeed Cache | PoC Script (Python) · Sep 2024 | Extracts `wordpress_logged_in_*` session cookies from exposed `wp-content/debug.log` files. |
| **[FreeRDP-Out-of-Bounds-Read-CVE-2024-32459-](https://github.com/absholi7ly/FreeRDP-Out-of-Bounds-Read-CVE-2024-32459-)** | `CVE-2024-32459` · FreeRDP `< 3.5.0 / 2.11.6` | PoC Script (Python) · May 2024 | Investigates out-of-bounds read behavior in affected FreeRDP client/server versions. |
| **[Microsoft-Edge-Information-Disclosure](https://github.com/absholi7ly/Microsoft-Edge-Information-Disclosure)** | `CVE-2024-30056` · Microsoft Edge | Research Note · May 2024 | Brief write-up and reference assets for Chromium-based Edge information disclosure. |
| **[WordPress-XStore-theme-SQL-Injection](https://github.com/absholi7ly/WordPress-XStore-theme-SQL-Injection)** | `CVE-2024-33559` · XStore Theme | Write-up · May 2024 | Documents SQL injection arising from insufficient escaping and unprepared queries in XStore. |
| **[PHP-Injection-in-M4-PDF-Extensions](https://github.com/absholi7ly/PHP-Injection-in-M4-PDF-Extensions)** | `CVE-2023-50029` · M4 PDF Extensions | Write-up · Jun 2024 | Technical note on PHP code injection in the M4 PDF Extensions module. |

---

### V. Payload Reference Corpora

| Artifact | Focus | Classification & Status | Summary |
| :--- | :--- | :--- | :--- |
| **[XSS-Payloads-for-Bypassing-Filters-and-Firewalls](https://github.com/absholi7ly/XSS-Payloads-for-Bypassing-Filters-and-Firewalls)** | Cross-Site Scripting / WAF Testing | Reference Corpus · Sep 2024 | Curated set of 100 XSS payloads covering character encoding, whitespace insertion, nested/incomplete tags, event handlers, `String.fromCharCode`, and hybrid filter evasion vectors. |

---

<p align="center">
  <a href="../README.md">← Return to Observatory</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="mailto:abdualhadi.khalifa96@gmail.com">Direct Email</a>
</p>
