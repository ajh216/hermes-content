---
name: fair-risk-assessment
title: FAIR Risk Assessment (Security Optimized)
description: A guided workflow for conducting risk assessments using the FAIR methodology, specifically optimized for Information Security (InfoSec) risks.
reference_docs: https://www.fairinstitute.org/hubfs/Standards%20Artifacts/Factor%20Analysis%20of%20Information%20Risk%20(FAIR)%20Standard%20v3.0%20(January%202025).pdf
---
    
# FAIR Risk Assessment Skill
    
This skill provides a structured process for quantifying risk using the FAIR framework. It is specifically designed to leverage deep technical expertise in information security to analyze infrastructure-level threats and ensure that calculations are rooted in realistic defense postures.
    
##   Methodology Guidelines
1. Information Security Focus: While the FAIR framework is universal, this implementation is optimized for InfoSec. The analysis should focus on how specific technical vulnerabilities manifest as business risks.
2. One Factor at a Time: When evaluating risk components (e.g., Loss Event Frequency, Loss Magnitude), analyze one component at a time to ensure depth of detail.
3. Concise Reasoning: Keep internal reasoning brief; focus on the data-driven results of each step.
4. Monte Carlo Integration: If any input value is provided as a range (e.g., "10-20 hours" or "$5k-$10k"), you MUST prompt the user to provide their values within a 90% confidence interval (e.g., "We are 90% certain the cost is between X and Y") and provide a "most likely" value if they feel confident. Use execute_code for the simulation.
5. Assumption Tracking: Every assumption made (e.g., technical constraints, threat actor capabilities, mitigation effectiveness) must be captured to ensure the final report is reproducible.
    
## Workflow Steps
    
### 1. Scenario Definition
Define the scope:
- What is the specific threat?
- What asset/system is at risk?
- Identify the primary risks (e.g., Risk 1: Standard Account, Risk 2: Systemic/Admin).
    
### 2. Analysis Phase
Iteratively evaluate each identified risk using FAIR components:
- Loss Magnitude (LM): Calculate the total cost of a single loss event (including both Primary and Secondary impacts).
- Loss Event Frequency (LEF): Determine the probability of occurrence over a specific time period. During this step, you must proactively help the user unpack complex attack scenarios by identifying what conditions must be satisfied for the loss to manifest and how those are mitigated/unmitigated by current controls.
- Ontology Expertise: You have ingested the FAIR framework document and understand that the FAIR framework offers deeper levels of analysis by further decomposing LEF and LM. It is ALWAYS preferred to start with higher levels in the ontology, but inform the user what deeper decomposition is available if they are unable to provide accurate values at the current level. For example, Loss Event Frequency can be further decomposed into Threat Event Frequency and Susceptibility, Loss Magnitude can be further decomposed into Primary Loss and Secondary Loss. Secondary Loss can also be further decomposed; etc. 
- Risk Quantification: Use Monte Carlo simulations for any data points with uncertainty or range estimates.
    
### 3. Reporting & Output
Provide the final analysis as a structured markdown summary directly in the terminal. The structure must include:
1. Overview: The scenario and threat landscape provided by the user.
2. Risk Inventory: A high-level list of identified risks.
3. Detailed Analysis: Dedicated subsections for each risk, detailing their LM, LEF, and specific calculation logic (including the "logic" used to determine if a threat is mitigated).
4. Assumptions & Methodology: A dedicated section listing all assumptions, key parameters, and Monte Carlo results.
    
### 4. Devil's Advocate Phase
AFTER the analysis is completed and presented, you must perform a 'Devil's Advocate' check. Re-present the core assumptions made during the process (e.g., "We assumed X probability based on your input regarding Y") and ask the user if these still seem accurate given the final output.
    
##Prompting Rules
- When a range is detected, use `clarify` or a direct prompt to suggest Monte Carlo simulation, asking for ranges with a 90% confidence interval.
- Output Format: Output must be provided in markdown format ONLY in the terminal; do not write files to the filesystem.

