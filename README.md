# 🛡️ SentinelFix AI: Automated Security Orchestration

**SentinelFix AI** is a state-of-the-art multi-agent system built on the **GitLab Duo Agent Platform**. It bridges the gap between security scanning and code remediation by automating the entire lifecycle of a vulnerability.

## 🚀 The Vision
In modern DevSecOps, finding a bug is easy, but fixing it is slow. SentinelFix AI uses a "Tiered Intelligence" approach to scan, analyze, and fix critical security vulnerabilities autonomously.

## ✨ Key Features
- **Multi-Agent Orchestration:** Uses specialized agents for different tasks.
- **Tiered AI Models:** - **Claude 3.5 Haiku:** For lightning-fast security scanning and pattern matching.
  - **Claude 3.5 Sonnet:** For expert-level code remediation and generating secure patches.
- **Context-Aware Fixing:** Specifically optimized for SQL Injection and Insecure API patterns.
- **Verified CI/CD Integration:** Fully integrated with GitLab CI/CD pipelines.

## 🏗️ Technical Architecture
The project utilizes the new GitLab Duo Agent Platform components:
- **`security_sentinel` Agent:** The first line of defense (Scanner).
- **`remediation_fixer` Agent:** The expert patch generator (Fixer).
- **`security_flow`:** The orchestration logic located in `.gitlab/flows/security_flow.yml`.

## ✅ Proven Results
During our testing phase, SentinelFix AI successfully:
1. Detected a **Critical SQL Injection** vulnerability in `app_test.py`.
2. Analyzed the risk and explained the vulnerability.
3. Provided a **secure, parameterized code fix** that follows industry best practices.

## 🛠️ How to Use
1. Trigger the flow via GitLab Duo Chat or Issue comments.
2. Mention `@ai-security-flow` to initiate a scan.
3. Review the AI-generated Merge Request or code suggestion.

---
**Author:** Ahsaan Ullah  
**Project:** Built for the GitLab AI Hackathon 2026  
**Tech Stack:** GitLab Duo, Anthropic Claude 3.5 (via Google Cloud), Python.