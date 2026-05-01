# Granupas — Multi-Drug Resistant Tuberculosis | SPC Analytics Portfolio
**Employer:** Mitsubishi Tanabe Pharma Canada | **Location:** Mississauga, ON
**Role:** Data Analyst, Medical Affairs and RWE
**Candidate:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111

---

## Project Overview
This portfolio project applies Statistical Process Control (SPC) methodology to monitor real-world sputum culture conversion and treatment success outcomes in Canadian patients receiving Granupas (para-aminosalicylic acid) as part of combination therapy for multi-drug resistant tuberculosis (MDR-TB). The dual-chart framework tracks individual sputum conversion trajectories (XmR) and cohort-level culture conversion achievement rates (p-chart), enabling TB specialists to identify treatment-resistant subgroups and trigger rapid regimen adjustments. Results support Mitsubishi Tanabe's Medical Affairs evidence generation for Health Canada special access program applications, provincial TB program communications, and global TB health advocacy initiatives emphasizing Canadian contributions to MDR-TB management.

## Drug & Indication Summary
Granupas (para-aminosalicylic acid delayed-release granules) is a critical second-line anti-tuberculous agent administered as 4 g sachets three times daily (12 g/day total dose) as part of MDR-TB combination therapy regimens. PAS functions as a weak antituberculous agent combined with fluoroquinolones, bedaquiline, linezolid, and other agents in WHO-recommended MDR-TB regimens lasting 18–24 months. MDR-TB is a rare but critical public health concern in Canada, predominantly affecting immigrant populations with TB reactivation from endemic regions, institutional outbreaks in correctional and homeless populations, and rare primary MDR-TB transmission. Canadian real-world evidence quantifying PAS efficacy, tolerability (gastrointestinal side effects), and culture conversion timing is essential for Health Canada special access program justifications, provincial TB program resource allocation, and international TB control collaborations.

## SPC Methodology

### Chart 1: XmR Chart
- **Metric:** Monthly Sputum Culture Conversion Rate Index derived from rolling composite of sputum acid-fast bacilli (AFB) microscopy negativity, culture negativity, and time-to-conversion (measured in days from MDR-TB therapy initiation), normalized 0–100 scale
- **Center Line (xbar):** 84.2
- **Control Limits:** UCL/LCL calculated via moving range average (MR-bar) divided by 1.128, then multiplied by 3σ per standard NIST XmR procedure
- **OOC Events:** Out-of-control signals indicating treatment failure or delayed conversion flagged at months 4, 13, and 21
- **Interpretation:** Downward conversion index excursions identify patients at imminent risk of microbiologic treatment failure, potentially secondary to drug-resistant strains (XDR-TB, pre-XDR-TB), poor adherence, malabsorption, or suboptimal combination therapy synergy. Early OOC detection triggers rapid TB specialist consultation, mycobacterial susceptibility testing repeat, drug levels assessment, and regimen modification to preserve clinical outcomes and prevent transmission.

### Chart 2: p-Chart
- **Metric:** Proportion of patients achieving sputum culture negativity by Month 6 of MDR-TB combination therapy initiation per WHO TB treatment success criteria (culture conversion confirmed by two consecutive negative cultures ≥1 week apart)
- **Baseline Rate (p-bar):** 0.684 (68.4% culture conversion by Month 6)
- **Sample Size (n):** 100 assessable MDR-TB patients per monitoring cycle
- **OOC Events:** Culture conversion rate shifts detected at months 5, 14, and 22
- **Interpretation:** Upward OOC trends in Month 6 culture conversion rates strengthen Medical Affairs messaging regarding PAS-inclusive regimen efficacy in Canadian MDR-TB cohorts. Downward excursions trigger TB specialist and Mitsubishi Tanabe Medical Affairs consultation regarding regimen optimization, adjunctive immunotherapy consideration, and evaluation of emerging XDR-TB patterns in Canada's TB epidemiology.

## Real-World Evidence Implications
MDR-TB represents one of global tuberculosis control's most challenging problems; Canadian RWE is particularly valuable given Canada's low TB burden, which concentrates cases among high-risk populations where molecular epidemiology and pharmacokinetic optimization are essential. SPC monitoring quantifies PAS-inclusive regimen efficacy across Canadian TB programs—provincial health authority TB clinics, university teaching hospitals, and community health center TB directly observed therapy (DOT) programs—generating robust evidence for Health Canada special access program renewals, provincial TB guideline development, and international TB alliance collaborations. Monthly RWE reporting enables rapid identification of adverse effects (gastrointestinal intolerance, crystalluria, hypothyroidism) and supports continuous quality improvement in MDR-TB patient support systems and adherence monitoring strategies.

## Technical Implementation
- **Language:** Python 3.x (NumPy for mycobacteriology and epidemiologic statistical analysis, matplotlib for TB treatment timeline and conversion trajectory visualization, reportlab for PDF document assembly)
- **SPC Engine:** Custom XmR + p-chart pipeline with automated out-of-control detection using Nelson rules and Western Electric criteria adapted for infectious disease and mycobacteriology outcome monitoring
- **Visualization:** Side-by-side dual-chart layout (11.5"×4") applying Mitsubishi Tanabe corporate branding (silver-gray, medical blue, and white with public health accents)
- **Output:** High-resolution PNG charts embedded in ATS-compliant PDF cover letter for portfolio submission

## Relevance to Mitsubishi Tanabe Pharma Canada
Mitsubishi Tanabe's global commitment to infectious disease therapeutics and second-line TB agent stewardship directly aligns with this Granupas portfolio piece. Demonstrating sophisticated RWE analytics in a critical MDR-TB component therapy signals capability to support Medical Affairs in TB health outcomes evidence generation, provincial TB program engagement, and global TB control advocacy. SPC methodology expertise in rare but serious infectious disease monitoring positions applicants as analytical leaders qualified to drive real-world evidence strategies that strengthen Granupas' accessibility through Canadian special access programs and support provincial TB control infrastructure development.
