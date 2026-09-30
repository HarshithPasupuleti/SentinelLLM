
# Literature Survey

## 1. Introduction

During the initial research phase, existing studies on Large Language Model (LLM) security were explored to understand prompt injection, jailbreak attacks, and available defense mechanisms.

The literature review focused on different approaches, including prompt-based detection, mutation-based verification, visual analytics, context-aware red teaming, and layered security mechanisms.

## 2. Studies Reviewed

### 2.1 DualGuard – Effective Defense Strategies Against Jailbreaking in Large Language Models

**Publication:** IEEE Access, 2026

**Research Focus:** Defense against jailbreak attacks using semantic evaluation and policy verification.

**Approach:** The framework combines semantic self-evaluation by the target LLM with an independent policy-verification mechanism. The verification signals are combined to decide whether a response should be released or suppressed.

**Relevance:** This work motivated the use of multiple independent security checks rather than depending on a single detection mechanism.

### 2.2 JailGuard – A Universal Detection Framework for LLM Prompt-Based Attacks

**Research Focus:** Detecting prompt-based attacks through input mutations and response divergence.

**Approach:** The framework generates variations of an input prompt and examines differences in model responses to identify potentially malicious prompts.

**Relevance:** This research motivated the proposed mutation-based verification layer in our security gateway.

### 2.3 JailbreakHunter – Visual Analytics for Jailbreak Discovery

**Publication:** IEEE Transactions on Visualization and Computer Graphics, 2025

**Research Focus:** Discovering jailbreak prompts from large-scale human–LLM conversational datasets.

**Approach:** It uses multiple levels of analysis, including group-level, conversation-level, and turn-level investigation.

**Relevance:** This study highlighted the importance of examining conversation patterns instead of considering only isolated prompts.

### 2.4 JailbreakLens – Visual Analysis of Jailbreak Attacks Against Large Language Models

**Publication:** IEEE Transactions on Visualization and Computer Graphics, 2025

**Research Focus:** Understanding jailbreak prompt components and their influence on LLM behaviour.

**Approach:** It analyzes prompt components, perturbations, and attack patterns through visual analytics.

**Relevance:** This work helped identify the importance of understanding how malicious prompts are structured.

### 2.5 RedAgent – An Autonomous Agent for Context-Aware Red Teaming of LLM Jailbreaks

**Publication:** IEEE Transactions on Dependable and Secure Computing, 2026

**Research Focus:** Context-aware red teaming of LLM jailbreak attacks.

**Approach:** It explores autonomous adversarial testing strategies that consider context while investigating jailbreak vulnerabilities.

**Relevance:** This research motivated the consideration of context-aware security analysis and adaptive testing.

## 3. Research Observations

The reviewed studies demonstrate different approaches to LLM security:

- Layered verification can provide complementary security checks.
- Mutation-based analysis can help identify adversarial prompt behaviour.
- Visual analytics can reveal patterns in jailbreak conversations.
- Context-aware testing can help investigate sophisticated attacks.
- Prompt classification can provide an initial security screening mechanism.

## 4. Identified Research Direction

Based on the reviewed studies, the project explores an adaptive and explainable security gateway that combines prompt-level threat detection, risk assessment, policy enforcement, and additional proposed verification mechanisms.

The objective is to investigate a structured defense approach that can analyze incoming prompts and support explainable security decisions.

## 5. Conclusion

The literature survey provided the research foundation for the proposed security gateway. The reviewed approaches helped identify useful defense techniques and motivated the design of a multi-layer security architecture.

The proposed architecture extends these research directions into a unified security gateway design. The reviewed research components are not necessarily implemented in the current prototype.
