# Radicava — Amyotrophic Lateral Sclerosis | SPC Analytics Portfolio
**Employer:** Mitsubishi Tanabe Pharma Canada | **Location:** Mississauga, ON
**Role:** Data Analyst, Medical Affairs and RWE
**Candidate:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111

---

## Project Overview
This portfolio project applies Statistical Process Control (SPC) methodology to monitor real-world functional decline and treatment efficacy outcomes in Canadian patients receiving Radicava (edaravone) for amyotrophic lateral sclerosis (ALS). The dual-chart framework tracks individual ALSFRS-R (ALS Functional Rating Scale-Revised) trajectories (XmR) and cohort-level slowed-decline achievement rates (p-chart), enabling ALS specialty centers to identify accelerated decline episodes and implement care escalation. Results support Mitsubishi Tanabe's Medical Affairs evidence generation for Health Canada regulatory communications, provincial formulary positioning, and ALS specialist physician engagement in Canada's evolving treatment landscape.

## Drug & Indication Summary
Radicava (edaravone) is an intravenous free radical scavenger approved in Canada (2018) for amyotrophic lateral sclerosis, a rapidly progressive neurodegenerative disease causing motor neuron death and functional paralysis. Edaravone's mechanism—antioxidant-mediated neuroprotection—slows ALS functional decline approximately 33% compared to placebo in the pivotal Japanese Phase III trial, translating to ~3-month functional preservation at 6 months of therapy. Radicava is administered in 28-day treatment cycles (14 days on 60 mg/100 mL daily IV infusion, 14 days off), requiring reliable venous access and specialized infusion nursing. Canadian real-world evidence beyond the Japanese trial population is essential for provincial drug plan negotiations, ALS specialist guideline engagement, and health system infrastructure planning for infusion center capacity.

## SPC Methodology

### Chart 1: XmR Chart
- **Metric:** Monthly ALSFRS-R composite index normalized to 0–100 scale (higher scores indicate superior function retention; baseline ~40 maps to index ~85, reflecting expected decline trajectory)
- **Center Line (xbar):** 84.2
- **Control Limits:** UCL/LCL calculated via moving range average (MR-bar) divided by 1.128, then multiplied by 3σ per standard NIST XmR procedure
- **OOC Events:** Out-of-control signals indicating accelerated functional decline flagged at months 4, 13, and 21
- **Interpretation:** ALSFRS-R index downward spikes identify patient subgroups experiencing rapid disease progression exceeding expected edaravone-slowed trajectories. Early OOC detection triggers rapid neurology assessment, baseline cognitive screening for frontotemporal dementia overlap, consideration of palliative care transition or experimental trial enrollment, and family psychosocial support intensification.

### Chart 2: p-Chart
- **Metric:** Proportion of patients demonstrating slowed functional decline (ALSFRS-R decline <6 points per 6-month period versus natural history baseline decline of ~12 points per 6 months) assessed at 6-month assessment intervals per Radicava pivotal trial success criteria
- **Baseline Rate (p-bar):** 0.724 (72.4% slowed-decline achievement)
- **Sample Size (n):** 100 assessable ALS patients per monitoring cycle
- **OOC Events:** Slowed-decline rate shifts detected at months 5, 14, and 22
- **Interpretation:** Upward OOC trends in slowed-decline achievement strengthen Medical Affairs positioning of Radicava efficacy in diverse Canadian ALS populations (age, disease stage, comorbidity profiles). Downward excursions trigger ALS center case reviews evaluating infusion adherence, medication interactions (riluzole, sodium phenylbutyrate-taurursodiol), and consideration of combination therapy strategies.

## Real-World Evidence Implications
Radicava's Canadian RWE evidence base is uniquely positioned as a bridge between Japanese Phase III trial data and North American health system realities. The pivotal trial enrolled primarily Japanese patients; SPC-enabled Canadian RWE quantifies edaravone's functional preservation efficacy in ethnically diverse Canadian ALS populations with varied disease phenotypes, comorbidity patterns, and access to specialized neurology centers. Monthly RWE reporting supports Health Canada post-market surveillance commitments, strengthens provincial drug plan arguments versus ciliary neurotrophic factor and sodium phenylbutyrate-taurursodiol combination therapy, and drives ALS specialty center engagement in continuous quality improvement for infusion protocol optimization.

## Technical Implementation
- **Language:** Python 3.x (NumPy for neurodegenerative disease functional outcome analysis, matplotlib for ALSFRS-R decline trajectory visualization, reportlab for PDF document assembly)
- **SPC Engine:** Custom XmR + p-chart pipeline with automated out-of-control detection using Nelson rules and Western Electric criteria adapted for progressive neurodegenerative disease monitoring
- **Visualization:** Side-by-side dual-chart layout (11.5"×4") applying Mitsubishi Tanabe brand standards (corporate silver-gray, medical blue, and white)
- **Output:** High-resolution PNG charts embedded in ATS-compliant PDF cover letter for portfolio presentation

## Relevance to Mitsubishi Tanabe Pharma Canada
Mitsubishi Tanabe's therapeutic expertise in CNS and rare neurological disorders directly aligns with this Radicava portfolio piece. Demonstrating sophisticated RWE analytics in a specialty neurodegenerative disease product signals capability to support Medical Affairs in ALS health outcomes evidence generation, neurology specialist engagement, and provincial health system advocacy. SPC methodology mastery in progressive disease monitoring positions applicants as analytical leaders qualified to drive real-world evidence strategies that strengthen Radicava's Canadian market access and support ALS specialist guideline development.
