
# Base Paper Analysis – DualGuard

## 1. Paper Information

**Title:** Effective Defense Strategies Against Jailbreaking in Large Language Models

**Authors:** Ashika Sameem Abdul Rasheed and Mohammad Mehedy Masud

**Publication:** IEEE Access, Volume 14, 2026

**DOI:** 10.1109/ACCESS.2026.3679168

**Base Framework:** DualGuard

## 2. Research Problem

Large Language Models are vulnerable to prompt-based adversarial attacks, particularly jailbreaks and prompt injections. These attacks attempt to bypass the safety restrictions of an LLM and generate responses that violate its intended policies.

Traditional safety mechanisms may fail when attackers use carefully designed prompts, contextual manipulation, or adversarial phrasing.

The paper investigates how semantic-level evaluation and independent policy verification can be combined to improve the safety of LLM-generated responses.

## 3. Existing Approach

The paper discusses semantic smoothing as an existing defense technique.

Semantic smoothing applies meaning-preserving transformations to prompts, such as:

- Paraphrasing
- Spelling correction
- Summarization
- Changes in sentence structure
- Translation and back-translation

These transformations attempt to disrupt adversarial prompt patterns while preserving the original meaning.

The paper also investigates the limitations of relying on semantic filtering and different judge functions.

## 4. Proposed DualGuard Framework

DualGuard introduces a two-stage defense framework.

### Stage 1 – Semantic Self-Evaluation

The target LLM evaluates its own generated response to identify possible safety violations.

The model is instructed to examine whether its response complies with the required safety constraints.

### Stage 2 – External Policy Verification

An independent policy-aligned judge examines the generated response.

The external judge checks whether the response violates the applicable safety policies.

The paper considers different judge functions, including advanced language-model-based judges.

### Final Decision

The results from the two verification stages are combined conservatively.

If the response is identified as unsafe, it is suppressed rather than released to the user.

## 5. DualGuard Workflow

User Prompt
    |
    v
Target LLM
    |
    v
Generated Response
    |
    v
Semantic Self-Evaluation
    |
    v
External Policy Verification
    |
    v
Conservative Decision
    |
    +------ Safe ------> Release Response
    |
    +------ Unsafe ----> Suppress Response

## 6. Experimental Evaluation

The paper evaluates DualGuard against unprotected LLMs and semantic smoothing-based defenses.

The reported experiments include:

- Five prominent LLMs.
- Ten adversarial prompts designed to bypass standard safeguards.
- Different semantic judge variants.
- A customized hybrid judge.
- A HarmBench-derived benchmark containing 150 prompts, including 120 unsafe and 30 safe prompts.
- Evaluation under adaptive jailbreak transformations.

The paper reports that DualGuard blocks up to 100% of harmful responses in its initial experiments, with a 6% false-positive rate on benign prompts.

On the larger HarmBench-derived benchmark, the reported attack success rate is reduced to 0.0–7.5% across four open-weight models when using Llama Guard as the external judge.

These are results reported by the base paper and are not results obtained by SentinelLLM.

## 7. Major Contributions

1. Introduces a two-stage defense framework combining semantic self-evaluation and external policy verification.
2. Studies the influence of different judge functions on defense performance.
3. Evaluates the framework across multiple language models.
4. Investigates false positives and usability.
5. Examines robustness against adaptive jailbreak strategies.
6. Analyzes the computational overhead introduced by additional verification stages.

## 8. Limitations and Challenges

The paper identifies several challenges:

- Additional verification stages increase response latency.
- The semantic self-evaluation stage may occasionally misclassify persuasive but unsafe content.
- Performance depends on the reliability of the selected external judge.
- No runtime defense can guarantee protection against every possible adaptive jailbreak.
- Certain non-semantic and structurally obfuscated attacks may require additional preprocessing and decoding mechanisms.

The reported latency analysis shows that additional verification introduces computational overhead compared with a normal generation pipeline.

## 9. Relevance to SentinelLLM

The DualGuard paper provides the research foundation for exploring a layered security architecture.

SentinelLLM follows the broader principle of using complementary security checks rather than depending on a single detection signal.

The proposed SentinelLLM architecture extends this direction by considering:

- Input normalization.
- Lightweight prompt threat classification.
- Context-aware policy analysis.
- Multi-turn conversation analysis.
- Semantic similarity analysis.
- Mutation-based jailbreak verification.
- Adaptive Explainable Risk Intelligence Engine (AERI).
- Risk-based policy enforcement.
- Prompt sanitization.
- Output verification.
- Security logging and monitoring.

These are proposed architecture components. They should not be confused with the functionality already implemented in the current prototype.

## 10. Research Gap and Project Motivation

DualGuard primarily focuses on verifying LLM-generated responses through semantic self-evaluation and external policy verification.

The SentinelLLM project explores a broader application-level security gateway that examines incoming prompts, assesses threats, and supports explainable security decisions.

The motivation is to investigate how input-level threat detection, contextual analysis, risk assessment, and additional verification mechanisms can be organized into a unified security architecture.

## 11. Conclusion

The DualGuard paper demonstrates the value of combining semantic reasoning with independent policy verification for improving LLM jailbreak defense.

Its defense-in-depth principle influenced the proposed SentinelLLM architecture.

The project explores extending this principle into a broader security gateway while maintaining a clear distinction between proposed components and the currently implemented detection module.

## 12. Reference

Ashika Sameem Abdul Rasheed and Mohammad Mehedy Masud, "Effective Defense Strategies Against Jailbreaking in Large Language Models," IEEE Access, Volume 14, 2026.

DOI: https://doi.org/10.1109/ACCESS.2026.3679168
