# Enterprise Value Chain Diagrams Summary [ALL]

Auto-generated visualization pack compiled from validated knowledge graph index.

---

## 1. End-to-End Value Chain Process Flowchart
```mermaid
flowchart TD
  %% Style Classes
  classDef processStep fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f8fafc,rx:8,ry:8;
  classDef controlPolicy fill:#1e1b4b,stroke:#a855f7,stroke-width:2px,stroke-dasharray: 4 4,color:#f3e8ff,rx:4,ry:4;
  classDef valueStream fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5,rx:12,ry:12;

  subgraph Subgraph_ValueStreams ["<b>Enterprise Value Streams</b>"]
    clinical_patient_care_stream[["<b>Stream: Clinical Patient Access &amp; Inpatient Care Delivery Value Stream</b><br/><small>clinical_patient_care_stream</small>"]]:::valueStream
    financial_close_reporting_stream[["<b>Stream: Financial Close, Consolidation &amp; Regulatory Reporting Stream</b><br/><small>financial_close_reporting_stream</small>"]]:::valueStream
    hospital_revenue_cycle_stream[["<b>Stream: Hospital Revenue Cycle &amp; Cash Reconciliation Value Stream</b><br/><small>hospital_revenue_cycle_stream</small>"]]:::valueStream
    procure_to_pay_stream[["<b>Stream: Procure to Pay (P2P) Operational Value Stream</b><br/><small>procure_to_pay_stream</small>"]]:::valueStream
    strategic_sourcing_stream[["<b>Stream: Strategic Sourcing &amp; Contracting Value Stream</b><br/><small>strategic_sourcing_stream</small>"]]:::valueStream
  end

  subgraph Subgraph_H2R_talent_acquisition ["<b>Talent Acquisition & Onboarding Phase</b>"]
    h2r_001_job_requisition_posting["<b>Job Requisition Definition &amp; Posting</b><br/><small>ID: h2r_001_job_requisition_posting</small><br/>⏱ 48.0h | 💰 $120.0 | ⚡ 10% auto"]:::processStep
    h2r_002_candidate_screening_interview["<b>Candidate Screening &amp; Interview Execution</b><br/><small>ID: h2r_002_candidate_screening_interview</small><br/>⏱ 168.0h | 💰 $800.0 | ⚡ 30% auto"]:::processStep
    h2r_003_offer_letter_onboarding["<b>Offer Letter Generation &amp; Employee Onboarding</b><br/><small>ID: h2r_003_offer_letter_onboarding</small><br/>⏱ 48.0h | 💰 $150.0 | ⚡ 70% auto"]:::processStep
  end

  subgraph Subgraph_H2R_talent_management_payroll ["<b>Payroll, Performance & Offboarding Phase</b>"]
    h2r_004_payroll_benefits_enrollment["<b>Payroll &amp; Benefits Enrollment Processing</b><br/><small>ID: h2r_004_payroll_benefits_enrollment</small><br/>⏱ 24.0h | 💰 $45.0 | ⚡ 85% auto"]:::processStep
    h2r_005_performance_compensation_review["<b>Performance &amp; Compensation Review</b><br/><small>ID: h2r_005_performance_compensation_review</small><br/>⏱ 120.0h | 💰 $200.0 | ⚡ 40% auto"]:::processStep
    h2r_006_separation_offboarding_settlement["<b>Separation, Offboarding &amp; Final Settlement</b><br/><small>ID: h2r_006_separation_offboarding_settlement</small><br/>⏱ 48.0h | 💰 $300.0 | ⚡ 50% auto"]:::processStep
  end

  subgraph Subgraph_R2R_subledger_reconciliation ["<b>Subledger Ingestion & Substantiation Phase</b>"]
    r2r_001_journal_entry_recording["<b>General Ledger Journal Recording &amp; Subledger Ingestion</b><br/><small>ID: r2r_001_journal_entry_recording</small><br/>⏱ 8.0h | 💰 $18.0 | ⚡ 82% auto"]:::processStep
    r2r_002_intercompany_reconciliation["<b>Intercompany Transaction Matching &amp; Elimination</b><br/><small>ID: r2r_002_intercompany_reconciliation</small><br/>⏱ 12.0h | 💰 $35.0 | ⚡ 75% auto"]:::processStep
    r2r_003_balance_sheet_substantiation["<b>Balance Sheet Account Substantiation &amp; Reconciliation</b><br/><small>ID: r2r_003_balance_sheet_substantiation</small><br/>⏱ 16.0h | 💰 $45.0 | ⚡ 70% auto"]:::processStep
  end

  subgraph Subgraph_R2R_close_reporting ["<b>Financial Close & Group Reporting Phase</b>"]
    r2r_004_financial_close_consolidation["<b>Financial Close Orchestration &amp; Group Consolidation</b><br/><small>ID: r2r_004_financial_close_consolidation</small><br/>⏱ 20.0h | 💰 $65.0 | ⚡ 80% auto"]:::processStep
    r2r_005_statutory_financial_reporting["<b>Statutory, Tax &amp; Management Financial Reporting</b><br/><small>ID: r2r_005_statutory_financial_reporting</small><br/>⏱ 14.0h | 💰 $50.0 | ⚡ 65% auto"]:::processStep
  end

  subgraph Subgraph_S2P_sourcing ["<b>Strategic Sourcing & Contracting Phase</b>"]
    s2p_001_spend_analysis_need_id["<b>Spend Analysis &amp; Need Identification</b><br/><small>ID: s2p_001_spend_analysis_need_id</small><br/>⏱ 12.0h | 💰 $45.0 | ⚡ 70% auto"]:::processStep
    s2p_002_supplier_discovery_qualification["<b>Supplier Discovery &amp; Qualification</b><br/><small>ID: s2p_002_supplier_discovery_qualification</small><br/>⏱ 48.0h | 💰 $120.0 | ⚡ 50% auto"]:::processStep
    s2p_003_sourcing_rfx_auction["<b>Strategic Sourcing &amp; RFx Execution</b><br/><small>ID: s2p_003_sourcing_rfx_auction</small><br/>⏱ 96.0h | 💰 $250.0 | ⚡ 65% auto"]:::processStep
    s2p_004_contracting_sla_negotiation["<b>Contracting &amp; SLA Negotiation</b><br/><small>ID: s2p_004_contracting_sla_negotiation</small><br/>⏱ 72.0h | 💰 $300.0 | ⚡ 40% auto"]:::processStep
  end

  subgraph Subgraph_S2P_procure_to_pay ["<b>Procure-to-Pay (P2P) Phase</b>"]
    s2p_005_purchase_requisition_po["<b>Purchase Requisition &amp; PO Issuance</b><br/><small>ID: s2p_005_purchase_requisition_po</small><br/>⏱ 8.0h | 💰 $18.0 | ⚡ 90% auto"]:::processStep
    s2p_006_goods_services_receipt["<b>Goods &amp; Services Receipt Verification</b><br/><small>ID: s2p_006_goods_services_receipt</small><br/>⏱ 6.0h | 💰 $12.5 | ⚡ 80% auto"]:::processStep
    s2p_007_invoice_verification_matching["<b>Invoice 3-Way Matching &amp; Exception Handling</b><br/><small>ID: s2p_007_invoice_verification_matching</small><br/>⏱ 16.0h | 💰 $22.0 | ⚡ 75% auto"]:::processStep
    s2p_008_payment_settlement_disbursement["<b>Payment Settlement &amp; Disbursement</b><br/><small>ID: s2p_008_payment_settlement_disbursement</small><br/>⏱ 4.0h | 💰 $8.5 | ⚡ 95% auto"]:::processStep
  end

  subgraph Subgraph_P2D_patient_access ["<b>Patient Access & Clearance Phase</b>"]
    p2d_001_patient_registration_scheduling["<b>Patient Registration &amp; Scheduling</b><br/><small>ID: p2d_001_patient_registration_scheduling</small><br/>⏱ 0.5h | 💰 $25.0 | ⚡ 65% auto"]:::processStep
    p2d_002_insurance_verification_prior_auth["<b>Insurance Verification &amp; Prior Authorization</b><br/><small>ID: p2d_002_insurance_verification_prior_auth</small><br/>⏱ 4.0h | 💰 $45.0 | ⚡ 70% auto"]:::processStep
  end

  subgraph Subgraph_P2D_inpatient_clinical_care ["<b>Clinical Care & Discharge Phase</b>"]
    p2d_003_clinical_admission_triage["<b>Clinical Admission &amp; Triage</b><br/><small>ID: p2d_003_clinical_admission_triage</small><br/>⏱ 1.5h | 💰 $120.0 | ⚡ 25% auto"]:::processStep
    p2d_004_care_delivery_order_execution["<b>Care Delivery &amp; Order Execution</b><br/><small>ID: p2d_004_care_delivery_order_execution</small><br/>⏱ 48.0h | 💰 $2800.0 | ⚡ 35% auto"]:::processStep
    p2d_005_discharge_planning_transition["<b>Discharge Planning &amp; Care Transition</b><br/><small>ID: p2d_005_discharge_planning_transition</small><br/>⏱ 3.5h | 💰 $180.0 | ⚡ 50% auto"]:::processStep
  end

  subgraph Subgraph_RCM_billing_submission ["<b>Billing Preparation & Submission Phase</b>"]
    rcm_001_charge_capture_coding["<b>Charge Capture &amp; Medical Coding</b><br/><small>ID: rcm_001_charge_capture_coding</small><br/>⏱ 12.0h | 💰 $85.0 | ⚡ 60% auto"]:::processStep
    rcm_002_claim_scrubbing_submission["<b>Claim Scrubbing &amp; Clearinghouse Submission</b><br/><small>ID: rcm_002_claim_scrubbing_submission</small><br/>⏱ 6.0h | 💰 $40.0 | ⚡ 88% auto"]:::processStep
  end

  subgraph Subgraph_RCM_adjudication_recovery ["<b>Adjudication & Denial Recovery Phase</b>"]
    rcm_003_payer_adjudication_remittance["<b>Payer Adjudication &amp; Remittance</b><br/><small>ID: rcm_003_payer_adjudication_remittance</small><br/>⏱ 120.0h | 💰 $15.0 | ⚡ 92% auto"]:::processStep
    rcm_004_denial_management_appeals["<b>Denial Management &amp; Appeals</b><br/><small>ID: rcm_004_denial_management_appeals</small><br/>⏱ 24.0h | 💰 $110.0 | ⚡ 35% auto"]:::processStep
  end

  subgraph Subgraph_RCM_settlement_reconciliation ["<b>Settlement & Ledger Reconciliation Phase</b>"]
    rcm_005_patient_billing_collections["<b>Patient Billing &amp; Collections</b><br/><small>ID: rcm_005_patient_billing_collections</small><br/>⏱ 48.0h | 💰 $35.0 | ⚡ 75% auto"]:::processStep
    rcm_006_cash_posting_reconciliation["<b>Cash Posting &amp; Subledger Reconciliation</b><br/><small>ID: rcm_006_cash_posting_reconciliation</small><br/>⏱ 8.0h | 💰 $50.0 | ⚡ 85% auto"]:::processStep
  end

  subgraph Subgraph_Governance ["<b>Governance & Control Policies</b>"]
    clinical_prior_auth_medical_necessity_policy(["<b>Policy: Medical Necessity &amp; Prior Authorization Governance Policy</b><br/><small>clinical_prior_auth_medical_necessity_policy</small>"]):::controlPolicy
    hipaa_phi_privacy_policy(["<b>Policy: HIPAA Security, Privacy &amp; PHI Governance Policy</b><br/><small>hipaa_phi_privacy_policy</small>"]):::controlPolicy
    sod_spending_limits_policy(["<b>Policy: Segregation of Duties &amp; Financial Authority Policy</b><br/><small>sod_spending_limits_policy</small>"]):::controlPolicy
    sox_financial_reporting_controls_policy(["<b>Policy: SOX 404 Financial Reporting Internal Controls &amp; Materiality Thresholds Policy</b><br/><small>sox_financial_reporting_controls_policy</small>"]):::controlPolicy
  end

  %% Process Flows & Policy Linkages
  data_journal_entry -. triggers .-> r2r_002_intercompany_reconciliation
  financial_close_reporting_stream -. governed by .-> sox_financial_reporting_controls_policy
  h2r_001_job_requisition_posting --> h2r_002_candidate_screening_interview
  h2r_002_candidate_screening_interview --> h2r_003_offer_letter_onboarding
  h2r_002_candidate_screening_interview -. exception_to .-> h2r_001_job_requisition_posting
  h2r_003_offer_letter_onboarding --> h2r_004_payroll_benefits_enrollment
  h2r_003_offer_letter_onboarding -. exception_to .-> h2r_002_candidate_screening_interview
  h2r_004_payroll_benefits_enrollment --> h2r_005_performance_compensation_review
  h2r_004_payroll_benefits_enrollment --> r2r_001_journal_entry_recording
  h2r_005_performance_compensation_review --> h2r_006_separation_offboarding_settlement
  h2r_006_separation_offboarding_settlement --> r2r_001_journal_entry_recording
  procure_to_pay_stream -. governed by .-> sod_spending_limits_policy
  r2r_001_journal_entry_recording --> r2r_002_intercompany_reconciliation
  r2r_001_journal_entry_recording -. governed by .-> sox_financial_reporting_controls_policy
  r2r_001_journal_entry_recording -. produces_artifact .-> data_journal_entry
  r2r_002_intercompany_reconciliation --> r2r_003_balance_sheet_substantiation
  r2r_002_intercompany_reconciliation -. governed by .-> sox_financial_reporting_controls_policy
  r2r_003_balance_sheet_substantiation --> r2r_004_financial_close_consolidation
  r2r_003_balance_sheet_substantiation -. governed by .-> sox_financial_reporting_controls_policy
  r2r_004_financial_close_consolidation --> r2r_005_statutory_financial_reporting
  r2r_004_financial_close_consolidation -. governed by .-> sox_financial_reporting_controls_policy
  r2r_005_statutory_financial_reporting -. governed by .-> sox_financial_reporting_controls_policy
  s2p_001_spend_analysis_need_id --> s2p_002_supplier_discovery_qualification
  s2p_001_spend_analysis_need_id -. governed by .-> sod_spending_limits_policy
  s2p_002_supplier_discovery_qualification --> s2p_003_sourcing_rfx_auction
  s2p_002_supplier_discovery_qualification -. governed by .-> sod_spending_limits_policy
  s2p_003_sourcing_rfx_auction --> s2p_004_contracting_sla_negotiation
  s2p_004_contracting_sla_negotiation --> s2p_005_purchase_requisition_po
  s2p_004_contracting_sla_negotiation -. governed by .-> sod_spending_limits_policy
  s2p_005_purchase_requisition_po --> s2p_006_goods_services_receipt
  s2p_005_purchase_requisition_po -. governed by .-> sod_spending_limits_policy
  s2p_006_goods_services_receipt --> s2p_007_invoice_verification_matching
  s2p_006_goods_services_receipt --> p2d_004_care_delivery_order_execution
  s2p_007_invoice_verification_matching --> s2p_008_payment_settlement_disbursement
  s2p_007_invoice_verification_matching -. exception_to .-> s2p_006_goods_services_receipt
  s2p_007_invoice_verification_matching -. governed by .-> sod_spending_limits_policy
  s2p_008_payment_settlement_disbursement --> r2r_001_journal_entry_recording
  s2p_008_payment_settlement_disbursement -. governed by .-> sod_spending_limits_policy
  strategic_sourcing_stream --> procure_to_pay_stream
  data_837_claim_file -. triggers .-> rcm_003_payer_adjudication_remittance
  data_electronic_health_record -. triggers .-> p2d_005_discharge_planning_transition
  kpi_average_length_of_stay -. impacted_by .-> p2d_005_discharge_planning_transition
  kpi_days_in_ar -. impacted_by .-> rcm_006_cash_posting_reconciliation
  kpi_initial_denial_rate -. impacted_by .-> rcm_004_denial_management_appeals
  p2d_001_patient_registration_scheduling --> p2d_002_insurance_verification_prior_auth
  p2d_001_patient_registration_scheduling -. governed by .-> hipaa_phi_privacy_policy
  p2d_002_insurance_verification_prior_auth --> p2d_003_clinical_admission_triage
  p2d_002_insurance_verification_prior_auth -. governed by .-> clinical_prior_auth_medical_necessity_policy
  p2d_003_clinical_admission_triage --> p2d_004_care_delivery_order_execution
  p2d_003_clinical_admission_triage -. governed by .-> hipaa_phi_privacy_policy
  p2d_004_care_delivery_order_execution --> p2d_005_discharge_planning_transition
  p2d_004_care_delivery_order_execution -. governed by .-> hipaa_phi_privacy_policy
  p2d_005_discharge_planning_transition --> rcm_001_charge_capture_coding
  p2d_005_discharge_planning_transition -. governed by .-> hipaa_phi_privacy_policy
  rcm_001_charge_capture_coding --> rcm_002_claim_scrubbing_submission
  rcm_001_charge_capture_coding -. governed by .-> hipaa_phi_privacy_policy
  rcm_002_claim_scrubbing_submission --> rcm_003_payer_adjudication_remittance
  rcm_002_claim_scrubbing_submission -. governed by .-> clinical_prior_auth_medical_necessity_policy
  rcm_003_payer_adjudication_remittance --> rcm_004_denial_management_appeals
  rcm_003_payer_adjudication_remittance -. governed by .-> hipaa_phi_privacy_policy
  rcm_004_denial_management_appeals --> rcm_005_patient_billing_collections
  rcm_004_denial_management_appeals -. governed by .-> clinical_prior_auth_medical_necessity_policy
  rcm_005_patient_billing_collections --> rcm_006_cash_posting_reconciliation
  rcm_005_patient_billing_collections -. governed by .-> hipaa_phi_privacy_policy
  rcm_006_cash_posting_reconciliation --> r2r_001_journal_entry_recording
  rcm_006_cash_posting_reconciliation -. governed by .-> hipaa_phi_privacy_policy
  clinical_patient_care_stream -. governed by .-> hipaa_phi_privacy_policy
  clinical_patient_care_stream --> hospital_revenue_cycle_stream
  hospital_revenue_cycle_stream -. governed by .-> clinical_prior_auth_medical_necessity_policy
  hospital_revenue_cycle_stream --> r2r_001_journal_entry_recording
```

---

## 2. RACI Role Handoff & Swimlane Sequence
```mermaid
flowchart LR
  %% RACI Swimlanes Styling
  classDef roleLane fill:#0f172a,stroke:#64748b,stroke-width:1px,color:#cbd5e1;
  classDef rNode fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#eff6ff,rx:6,ry:6;
  classDef aNode fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#fdf2f8,rx:6,ry:6;

  subgraph Sub_role_accounts_payable_clerk ["<b>Accounts Payable Clerk</b>"]
    s2p_007_invoice_verification_matching__R["<b>Invoice 3-Way Matching &amp; Exception Handling</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_008_payment_settlement_disbursement__R["<b>Payment Settlement &amp; Disbursement</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_attending_physician ["<b>Attending Physician</b>"]
    p2d_003_clinical_admission_triage__A["<b>Clinical Admission &amp; Triage</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    p2d_004_care_delivery_order_execution__A["<b>Care Delivery &amp; Order Execution</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    p2d_005_discharge_planning_transition__A["<b>Discharge Planning &amp; Care Transition</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_billing_specialist ["<b>Billing &amp; Accounts Receivable Specialist</b>"]
    rcm_003_payer_adjudication_remittance__R["<b>Payer Adjudication &amp; Remittance</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    rcm_005_patient_billing_collections__R["<b>Patient Billing &amp; Collections</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    rcm_006_cash_posting_reconciliation__R["<b>Cash Posting &amp; Subledger Reconciliation</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_category_manager ["<b>Category Manager</b>"]
    s2p_004_contracting_sla_negotiation__R["<b>Contracting &amp; SLA Negotiation</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_001_spend_analysis_need_id__A["<b>Spend Analysis &amp; Need Identification</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_002_supplier_discovery_qualification__A["<b>Supplier Discovery &amp; Qualification</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_003_sourcing_rfx_auction__A["<b>Strategic Sourcing &amp; RFx Execution</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_004_contracting_sla_negotiation__A["<b>Contracting &amp; SLA Negotiation</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_005_purchase_requisition_po__A["<b>Purchase Requisition &amp; PO Issuance</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_006_goods_services_receipt__A["<b>Goods &amp; Services Receipt Verification</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_consolidation_specialist ["<b>Financial Consolidation Specialist</b>"]
    r2r_002_intercompany_reconciliation__R["<b>Intercompany Transaction Matching &amp; Elimination</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    r2r_004_financial_close_consolidation__R["<b>Financial Close Orchestration &amp; Group Consolidation</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    r2r_005_statutory_financial_reporting__R["<b>Statutory, Tax &amp; Management Financial Reporting</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_finance_controller ["<b>Finance Controller</b>"]
    r2r_001_journal_entry_recording__A["<b>General Ledger Journal Recording &amp; Subledger Ingestion</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    r2r_002_intercompany_reconciliation__A["<b>Intercompany Transaction Matching &amp; Elimination</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    r2r_003_balance_sheet_substantiation__A["<b>Balance Sheet Account Substantiation &amp; Reconciliation</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    r2r_004_financial_close_consolidation__A["<b>Financial Close Orchestration &amp; Group Consolidation</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    r2r_005_statutory_financial_reporting__A["<b>Statutory, Tax &amp; Management Financial Reporting</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_006_cash_posting_reconciliation__A["<b>Cash Posting &amp; Subledger Reconciliation</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_007_invoice_verification_matching__A["<b>Invoice 3-Way Matching &amp; Exception Handling</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    s2p_008_payment_settlement_disbursement__A["<b>Payment Settlement &amp; Disbursement</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_general_ledger_accountant ["<b>General Ledger Accountant</b>"]
    r2r_001_journal_entry_recording__R["<b>General Ledger Journal Recording &amp; Subledger Ingestion</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    r2r_003_balance_sheet_substantiation__R["<b>Balance Sheet Account Substantiation &amp; Reconciliation</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_hiring_manager ["<b>Hiring Manager</b>"]
    h2r_001_job_requisition_posting__R["<b>Job Requisition Definition &amp; Posting</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    h2r_005_performance_compensation_review__R["<b>Performance &amp; Compensation Review</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    h2r_001_job_requisition_posting__A["<b>Job Requisition Definition &amp; Posting</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    h2r_002_candidate_screening_interview__A["<b>Candidate Screening &amp; Interview Execution</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    h2r_003_offer_letter_onboarding__A["<b>Offer Letter Generation &amp; Employee Onboarding</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    h2r_005_performance_compensation_review__A["<b>Performance &amp; Compensation Review</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_hr_business_partner ["<b>HR Business Partner</b>"]
    h2r_006_separation_offboarding_settlement__R["<b>Separation, Offboarding &amp; Final Settlement</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    h2r_006_separation_offboarding_settlement__A["<b>Separation, Offboarding &amp; Final Settlement</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_medical_coder ["<b>Certified Medical Coder</b>"]
    rcm_001_charge_capture_coding__R["<b>Charge Capture &amp; Medical Coding</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    rcm_002_claim_scrubbing_submission__R["<b>Claim Scrubbing &amp; Clearinghouse Submission</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    rcm_004_denial_management_appeals__R["<b>Denial Management &amp; Appeals</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_patient_access_specialist ["<b>Patient Access Specialist</b>"]
    p2d_001_patient_registration_scheduling__R["<b>Patient Registration &amp; Scheduling</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    p2d_002_insurance_verification_prior_auth__R["<b>Insurance Verification &amp; Prior Authorization</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_payroll_specialist ["<b>Payroll Specialist</b>"]
    h2r_004_payroll_benefits_enrollment__R["<b>Payroll &amp; Benefits Enrollment Processing</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    h2r_004_payroll_benefits_enrollment__A["<b>Payroll &amp; Benefits Enrollment Processing</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_procurement_specialist ["<b>Procurement Specialist</b>"]
    s2p_001_spend_analysis_need_id__R["<b>Spend Analysis &amp; Need Identification</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_002_supplier_discovery_qualification__R["<b>Supplier Discovery &amp; Qualification</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_003_sourcing_rfx_auction__R["<b>Strategic Sourcing &amp; RFx Execution</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_005_purchase_requisition_po__R["<b>Purchase Requisition &amp; PO Issuance</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    s2p_006_goods_services_receipt__R["<b>Goods &amp; Services Receipt Verification</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_rcm_director ["<b>Revenue Cycle Management Director</b>"]
    p2d_001_patient_registration_scheduling__A["<b>Patient Registration &amp; Scheduling</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_001_charge_capture_coding__A["<b>Charge Capture &amp; Medical Coding</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    p2d_002_insurance_verification_prior_auth__A["<b>Insurance Verification &amp; Prior Authorization</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_002_claim_scrubbing_submission__A["<b>Claim Scrubbing &amp; Clearinghouse Submission</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_003_payer_adjudication_remittance__A["<b>Payer Adjudication &amp; Remittance</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_004_denial_management_appeals__A["<b>Denial Management &amp; Appeals</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
    rcm_005_patient_billing_collections__A["<b>Patient Billing &amp; Collections</b><br/>Role: <b>Accountable (A)</b>"]:::aNode
  end

  subgraph Sub_role_talent_acquisition_specialist ["<b>Talent Acquisition Specialist</b>"]
    h2r_002_candidate_screening_interview__R["<b>Candidate Screening &amp; Interview Execution</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    h2r_003_offer_letter_onboarding__R["<b>Offer Letter Generation &amp; Employee Onboarding</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  subgraph Sub_role_triage_nurse ["<b>Triage &amp; Bedside Registered Nurse</b>"]
    p2d_003_clinical_admission_triage__R["<b>Clinical Admission &amp; Triage</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    p2d_004_care_delivery_order_execution__R["<b>Care Delivery &amp; Order Execution</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
    p2d_005_discharge_planning_transition__R["<b>Discharge Planning &amp; Care Transition</b><br/>Role: <b>Responsible (R)</b>"]:::rNode
  end

  h2r_001_job_requisition_posting__R --> h2r_002_candidate_screening_interview__R
  h2r_002_candidate_screening_interview__R --> h2r_003_offer_letter_onboarding__R
  h2r_003_offer_letter_onboarding__R --> h2r_004_payroll_benefits_enrollment__R
  h2r_004_payroll_benefits_enrollment__R --> h2r_005_performance_compensation_review__R
  h2r_004_payroll_benefits_enrollment__R --> r2r_001_journal_entry_recording__R
  h2r_005_performance_compensation_review__R --> h2r_006_separation_offboarding_settlement__R
  h2r_006_separation_offboarding_settlement__R --> r2r_001_journal_entry_recording__R
  r2r_001_journal_entry_recording__R --> r2r_002_intercompany_reconciliation__R
  r2r_002_intercompany_reconciliation__R --> r2r_003_balance_sheet_substantiation__R
  r2r_003_balance_sheet_substantiation__R --> r2r_004_financial_close_consolidation__R
  r2r_004_financial_close_consolidation__R --> r2r_005_statutory_financial_reporting__R
  s2p_001_spend_analysis_need_id__R --> s2p_002_supplier_discovery_qualification__R
  s2p_002_supplier_discovery_qualification__R --> s2p_003_sourcing_rfx_auction__R
  s2p_003_sourcing_rfx_auction__R --> s2p_004_contracting_sla_negotiation__R
  s2p_004_contracting_sla_negotiation__R --> s2p_005_purchase_requisition_po__R
  s2p_005_purchase_requisition_po__R --> s2p_006_goods_services_receipt__R
  s2p_006_goods_services_receipt__R --> s2p_007_invoice_verification_matching__R
  s2p_006_goods_services_receipt__R --> p2d_004_care_delivery_order_execution__R
  s2p_007_invoice_verification_matching__R --> s2p_008_payment_settlement_disbursement__R
  s2p_008_payment_settlement_disbursement__R --> r2r_001_journal_entry_recording__R
  p2d_001_patient_registration_scheduling__R --> p2d_002_insurance_verification_prior_auth__R
  p2d_002_insurance_verification_prior_auth__R --> p2d_003_clinical_admission_triage__R
  p2d_003_clinical_admission_triage__R --> p2d_004_care_delivery_order_execution__R
  p2d_004_care_delivery_order_execution__R --> p2d_005_discharge_planning_transition__R
  p2d_005_discharge_planning_transition__R --> rcm_001_charge_capture_coding__R
  rcm_001_charge_capture_coding__R --> rcm_002_claim_scrubbing_submission__R
  rcm_002_claim_scrubbing_submission__R --> rcm_003_payer_adjudication_remittance__R
  rcm_003_payer_adjudication_remittance__R --> rcm_004_denial_management_appeals__R
  rcm_004_denial_management_appeals__R --> rcm_005_patient_billing_collections__R
  rcm_005_patient_billing_collections__R --> rcm_006_cash_posting_reconciliation__R
  rcm_006_cash_posting_reconciliation__R --> r2r_001_journal_entry_recording__R
```

---

## 3. Enterprise IT Asset & Infrastructure Topology
```mermaid
flowchart TD
  %% Systems & Assets Styling
  classDef coreAsset fill:#14532d,stroke:#4ade80,stroke-width:2px,color:#f0fdf4,rx:8,ry:8;
  classDef subAsset fill:#064e3b,stroke:#2dd4bf,stroke-width:2px,color:#f0fdfa,rx:6,ry:6;
  classDef stepDep fill:#1e293b,stroke:#94a3b8,stroke-width:1px,color:#e2e8f0,rx:4,ry:4;

  subgraph Subgraph_EnterpriseSystems ["<b>Enterprise Core IT Systems & Assets</b>"]
    asset_erp_system["<b>Enterprise Core ERP (SAP S/4HANA)</b><br/><small>Type: it_application | SLA: 99.95% | Max TPS: 2500</small>"]:::coreAsset
    asset_hcm_platform["<b>Human Capital Management (HCM) Platform</b><br/><small>Type: it_application | SLA: 99.95% | Max TPS: 0</small>"]:::coreAsset
    asset_payroll_engine["<b>Enterprise Payroll &amp; Tax Engine</b><br/><small>Type: it_application | SLA: 99.99% | Max TPS: 0</small>"]:::coreAsset
    asset_ehr_system["<b>Electronic Health Record Platform (EHR)</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 0</small>"]:::coreAsset
    asset_pacs_lis_system["<b>Diagnostic PACS &amp; Laboratory Information System (LIS)</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 0</small>"]:::coreAsset
    asset_rcm_clearinghouse["<b>Revenue Cycle EDI Clearinghouse &amp; Billing Platform</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 0</small>"]:::coreAsset
    asset_crm_system["<b>Enterprise Cloud CRM &amp; CPQ Platform (Salesforce)</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 1200</small>"]:::subAsset
    asset_erp_system ==>|integrates with| asset_crm_system
    asset_eprocurement_portal["<b>Cloud e-Procurement &amp; Supplier Network Portal</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 800</small>"]:::subAsset
    asset_erp_system ==>|integrates with| asset_eprocurement_portal
    asset_financial_consolidation_system["<b>Enterprise Financial Consolidation &amp; Reporting System (SAP Group Reporting / OneStream)</b><br/><small>Type: it_application | SLA: 99.9% | Max TPS: 500</small>"]:::subAsset
    asset_erp_system ==>|integrates with| asset_financial_consolidation_system
    asset_payment_gateway["<b>Corporate Banking Payment Gateway &amp; ISO 20022 Router</b><br/><small>Type: api_gateway | SLA: 99.99% | Max TPS: 1500</small>"]:::subAsset
    asset_erp_system ==>|integrates with| asset_payment_gateway
  end

  subgraph Subgraph_ProcessBindings ["<b>Value Chain Process Workloads</b>"]
    proc_s2p_001_spend_analysis_need_id_asset_eprocurement_portal["Spend Analysis &amp; Need Identification"]:::stepDep
    proc_s2p_001_spend_analysis_need_id_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_s2p_002_supplier_discovery_qualification_asset_eprocurement_portal["Supplier Discovery &amp; Qualification"]:::stepDep
    proc_s2p_002_supplier_discovery_qualification_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_s2p_003_sourcing_rfx_auction_asset_eprocurement_portal["Strategic Sourcing &amp; RFx Execution"]:::stepDep
    proc_s2p_003_sourcing_rfx_auction_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_s2p_004_contracting_sla_negotiation_asset_eprocurement_portal["Contracting &amp; SLA Negotiation"]:::stepDep
    proc_s2p_004_contracting_sla_negotiation_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_s2p_005_purchase_requisition_po_asset_eprocurement_portal["Purchase Requisition &amp; PO Issuance"]:::stepDep
    proc_s2p_005_purchase_requisition_po_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_s2p_007_invoice_verification_matching_asset_eprocurement_portal["Invoice 3-Way Matching &amp; Exception Handling"]:::stepDep
    proc_s2p_007_invoice_verification_matching_asset_eprocurement_portal -. runs on .-> asset_eprocurement_portal
    proc_r2r_001_journal_entry_recording_asset_erp_system["General Ledger Journal Recording &amp; Subledger Ingestion"]:::stepDep
    proc_r2r_001_journal_entry_recording_asset_erp_system -. runs on .-> asset_erp_system
    proc_r2r_002_intercompany_reconciliation_asset_erp_system["Intercompany Transaction Matching &amp; Elimination"]:::stepDep
    proc_r2r_002_intercompany_reconciliation_asset_erp_system -. runs on .-> asset_erp_system
    proc_r2r_003_balance_sheet_substantiation_asset_erp_system["Balance Sheet Account Substantiation &amp; Reconciliation"]:::stepDep
    proc_r2r_003_balance_sheet_substantiation_asset_erp_system -. runs on .-> asset_erp_system
    proc_r2r_004_financial_close_consolidation_asset_erp_system["Financial Close Orchestration &amp; Group Consolidation"]:::stepDep
    proc_r2r_004_financial_close_consolidation_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_001_spend_analysis_need_id_asset_erp_system["Spend Analysis &amp; Need Identification"]:::stepDep
    proc_s2p_001_spend_analysis_need_id_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_004_contracting_sla_negotiation_asset_erp_system["Contracting &amp; SLA Negotiation"]:::stepDep
    proc_s2p_004_contracting_sla_negotiation_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_005_purchase_requisition_po_asset_erp_system["Purchase Requisition &amp; PO Issuance"]:::stepDep
    proc_s2p_005_purchase_requisition_po_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_006_goods_services_receipt_asset_erp_system["Goods &amp; Services Receipt Verification"]:::stepDep
    proc_s2p_006_goods_services_receipt_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_007_invoice_verification_matching_asset_erp_system["Invoice 3-Way Matching &amp; Exception Handling"]:::stepDep
    proc_s2p_007_invoice_verification_matching_asset_erp_system -. runs on .-> asset_erp_system
    proc_s2p_008_payment_settlement_disbursement_asset_erp_system["Payment Settlement &amp; Disbursement"]:::stepDep
    proc_s2p_008_payment_settlement_disbursement_asset_erp_system -. runs on .-> asset_erp_system
    proc_rcm_006_cash_posting_reconciliation_asset_erp_system["Cash Posting &amp; Subledger Reconciliation"]:::stepDep
    proc_rcm_006_cash_posting_reconciliation_asset_erp_system -. runs on .-> asset_erp_system
    proc_r2r_002_intercompany_reconciliation_asset_financial_consolidation_system["Intercompany Transaction Matching &amp; Elimination"]:::stepDep
    proc_r2r_002_intercompany_reconciliation_asset_financial_consolidation_system -. runs on .-> asset_financial_consolidation_system
    proc_r2r_003_balance_sheet_substantiation_asset_financial_consolidation_system["Balance Sheet Account Substantiation &amp; Reconciliation"]:::stepDep
    proc_r2r_003_balance_sheet_substantiation_asset_financial_consolidation_system -. runs on .-> asset_financial_consolidation_system
    proc_r2r_004_financial_close_consolidation_asset_financial_consolidation_system["Financial Close Orchestration &amp; Group Consolidation"]:::stepDep
    proc_r2r_004_financial_close_consolidation_asset_financial_consolidation_system -. runs on .-> asset_financial_consolidation_system
    proc_r2r_005_statutory_financial_reporting_asset_financial_consolidation_system["Statutory, Tax &amp; Management Financial Reporting"]:::stepDep
    proc_r2r_005_statutory_financial_reporting_asset_financial_consolidation_system -. runs on .-> asset_financial_consolidation_system
    proc_h2r_001_job_requisition_posting_asset_hcm_platform["Job Requisition Definition &amp; Posting"]:::stepDep
    proc_h2r_001_job_requisition_posting_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_h2r_002_candidate_screening_interview_asset_hcm_platform["Candidate Screening &amp; Interview Execution"]:::stepDep
    proc_h2r_002_candidate_screening_interview_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_h2r_003_offer_letter_onboarding_asset_hcm_platform["Offer Letter Generation &amp; Employee Onboarding"]:::stepDep
    proc_h2r_003_offer_letter_onboarding_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_h2r_004_payroll_benefits_enrollment_asset_hcm_platform["Payroll &amp; Benefits Enrollment Processing"]:::stepDep
    proc_h2r_004_payroll_benefits_enrollment_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_h2r_005_performance_compensation_review_asset_hcm_platform["Performance &amp; Compensation Review"]:::stepDep
    proc_h2r_005_performance_compensation_review_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_h2r_006_separation_offboarding_settlement_asset_hcm_platform["Separation, Offboarding &amp; Final Settlement"]:::stepDep
    proc_h2r_006_separation_offboarding_settlement_asset_hcm_platform -. runs on .-> asset_hcm_platform
    proc_s2p_008_payment_settlement_disbursement_asset_payment_gateway["Payment Settlement &amp; Disbursement"]:::stepDep
    proc_s2p_008_payment_settlement_disbursement_asset_payment_gateway -. runs on .-> asset_payment_gateway
    proc_h2r_004_payroll_benefits_enrollment_asset_payroll_engine["Payroll &amp; Benefits Enrollment Processing"]:::stepDep
    proc_h2r_004_payroll_benefits_enrollment_asset_payroll_engine -. runs on .-> asset_payroll_engine
    proc_h2r_006_separation_offboarding_settlement_asset_payroll_engine["Separation, Offboarding &amp; Final Settlement"]:::stepDep
    proc_h2r_006_separation_offboarding_settlement_asset_payroll_engine -. runs on .-> asset_payroll_engine
    proc_p2d_001_patient_registration_scheduling_asset_ehr_system["Patient Registration &amp; Scheduling"]:::stepDep
    proc_p2d_001_patient_registration_scheduling_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_p2d_002_insurance_verification_prior_auth_asset_ehr_system["Insurance Verification &amp; Prior Authorization"]:::stepDep
    proc_p2d_002_insurance_verification_prior_auth_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_p2d_003_clinical_admission_triage_asset_ehr_system["Clinical Admission &amp; Triage"]:::stepDep
    proc_p2d_003_clinical_admission_triage_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_p2d_004_care_delivery_order_execution_asset_ehr_system["Care Delivery &amp; Order Execution"]:::stepDep
    proc_p2d_004_care_delivery_order_execution_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_p2d_005_discharge_planning_transition_asset_ehr_system["Discharge Planning &amp; Care Transition"]:::stepDep
    proc_p2d_005_discharge_planning_transition_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_rcm_001_charge_capture_coding_asset_ehr_system["Charge Capture &amp; Medical Coding"]:::stepDep
    proc_rcm_001_charge_capture_coding_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_rcm_004_denial_management_appeals_asset_ehr_system["Denial Management &amp; Appeals"]:::stepDep
    proc_rcm_004_denial_management_appeals_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_rcm_005_patient_billing_collections_asset_ehr_system["Patient Billing &amp; Collections"]:::stepDep
    proc_rcm_005_patient_billing_collections_asset_ehr_system -. runs on .-> asset_ehr_system
    proc_p2d_004_care_delivery_order_execution_asset_pacs_lis_system["Care Delivery &amp; Order Execution"]:::stepDep
    proc_p2d_004_care_delivery_order_execution_asset_pacs_lis_system -. runs on .-> asset_pacs_lis_system
    proc_p2d_002_insurance_verification_prior_auth_asset_rcm_clearinghouse["Insurance Verification &amp; Prior Authorization"]:::stepDep
    proc_p2d_002_insurance_verification_prior_auth_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_001_charge_capture_coding_asset_rcm_clearinghouse["Charge Capture &amp; Medical Coding"]:::stepDep
    proc_rcm_001_charge_capture_coding_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_002_claim_scrubbing_submission_asset_rcm_clearinghouse["Claim Scrubbing &amp; Clearinghouse Submission"]:::stepDep
    proc_rcm_002_claim_scrubbing_submission_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_003_payer_adjudication_remittance_asset_rcm_clearinghouse["Payer Adjudication &amp; Remittance"]:::stepDep
    proc_rcm_003_payer_adjudication_remittance_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_004_denial_management_appeals_asset_rcm_clearinghouse["Denial Management &amp; Appeals"]:::stepDep
    proc_rcm_004_denial_management_appeals_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_005_patient_billing_collections_asset_rcm_clearinghouse["Patient Billing &amp; Collections"]:::stepDep
    proc_rcm_005_patient_billing_collections_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
    proc_rcm_006_cash_posting_reconciliation_asset_rcm_clearinghouse["Cash Posting &amp; Subledger Reconciliation"]:::stepDep
    proc_rcm_006_cash_posting_reconciliation_asset_rcm_clearinghouse -. runs on .-> asset_rcm_clearinghouse
  end

```

---

## 4. RACI Governance & Operational Execution Grid
# Enterprise RACI Governance Matrix [ALL]

> **RACI Legend**: **R** = Responsible (Executes) | **A** = Accountable (Approves) | **C** = Consulted (Inputs) | **I** = Informed (Notified)

## 1. Value Chain Process RACI Grid

| Step ID | Process Step Name | Accounts Payable Clerk | Attending Physician | Billing & Accounts Receivable Specialist | Category Manager | Compensation Analyst | Healthcare Compliance & Privacy Officer | Financial Consolidation Specialist | Credit & Risk Manager | Enterprise Customer | Finance Controller | General Ledger Accountant | Hiring Manager | HR Business Partner | Internal Auditor | Certified Medical Coder | Patient / Healthcare Consumer | Patient Access Specialist | Payroll Specialist | Procurement Specialist | Revenue Cycle Management Director | Sales Operations Specialist | Supplier / Vendor | Talent Acquisition Specialist | Triage & Bedside Registered Nurse |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `h2r_001_job_requisition_posting` | **Job Requisition Definition & Posting** | - | - | - | - | C | - | - | - | - | - | - | **R**, **A** | C | - | - | - | - | - | - | - | - | - | I | - |
| `h2r_002_candidate_screening_interview` | **Candidate Screening & Interview Execution** | - | - | - | - | - | - | - | - | - | - | - | **A** | C | - | - | - | - | - | - | - | - | - | **R** | - |
| `h2r_003_offer_letter_onboarding` | **Offer Letter Generation & Employee Onboarding** | - | - | - | - | C | - | - | - | - | - | - | **A** | - | - | - | - | - | I | - | - | - | - | **R** | - |
| `h2r_004_payroll_benefits_enrollment` | **Payroll & Benefits Enrollment Processing** | - | - | - | - | - | - | - | - | - | I | - | - | C | - | - | - | - | **R**, **A** | - | - | - | - | - | - |
| `h2r_005_performance_compensation_review` | **Performance & Compensation Review** | - | - | - | - | C | - | - | - | - | - | - | **R**, **A** | C | - | - | - | - | I | - | - | - | - | - | - |
| `h2r_006_separation_offboarding_settlement` | **Separation, Offboarding & Final Settlement** | - | - | - | - | - | - | - | - | - | - | - | C | **R**, **A** | - | - | - | - | I | - | - | - | - | - | - |
| `p2d_001_patient_registration_scheduling` | **Patient Registration & Scheduling** | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | C | **R** | - | - | **A** | - | - | - | I |
| `p2d_002_insurance_verification_prior_auth` | **Insurance Verification & Prior Authorization** | - | C | - | - | - | - | - | - | - | - | - | - | - | - | - | I | **R** | - | - | **A** | - | - | - | - |
| `p2d_003_clinical_admission_triage` | **Clinical Admission & Triage** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | I | C | - | - | - | - | - | - | **R** |
| `p2d_004_care_delivery_order_execution` | **Care Delivery & Order Execution** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | C | I | - | - | - | - | - | - | - | **R** |
| `p2d_005_discharge_planning_transition` | **Discharge Planning & Care Transition** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | C | - | - | - | I | - | - | - | **R** |
| `r2r_001_journal_entry_recording` | **General Ledger Journal Recording & Subledger Ingestion** | C | - | C | - | - | - | - | - | - | **A** | **R** | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_002_intercompany_reconciliation` | **Intercompany Transaction Matching & Elimination** | - | - | - | - | - | - | **R** | - | - | **A** | C | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_003_balance_sheet_substantiation` | **Balance Sheet Account Substantiation & Reconciliation** | - | - | - | - | - | - | C | - | - | **A** | **R** | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_004_financial_close_consolidation` | **Financial Close Orchestration & Group Consolidation** | - | - | - | - | - | - | **R** | - | - | **A** | C | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_005_statutory_financial_reporting` | **Statutory, Tax & Management Financial Reporting** | - | - | - | - | - | - | **R** | - | - | **A** | I | - | - | C | - | - | - | - | - | - | - | - | - | - |
| `rcm_001_charge_capture_coding` | **Charge Capture & Medical Coding** | - | C | - | - | - | I | - | - | - | - | - | - | - | - | **R** | - | - | - | - | **A** | - | - | - | - |
| `rcm_002_claim_scrubbing_submission` | **Claim Scrubbing & Clearinghouse Submission** | - | - | - | - | - | I | - | - | - | - | - | - | - | - | **R** | - | C | - | - | **A** | - | - | - | - |
| `rcm_003_payer_adjudication_remittance` | **Payer Adjudication & Remittance** | - | - | **R** | - | - | - | - | - | - | I | - | - | - | - | C | - | - | - | - | **A** | - | - | - | - |
| `rcm_004_denial_management_appeals` | **Denial Management & Appeals** | - | C | - | - | - | I | - | - | - | - | - | - | - | - | **R** | - | - | - | - | **A** | - | - | - | - |
| `rcm_005_patient_billing_collections` | **Patient Billing & Collections** | - | - | **R** | - | - | I | - | - | - | - | - | - | - | - | - | C | - | - | - | **A** | - | - | - | - |
| `rcm_006_cash_posting_reconciliation` | **Cash Posting & Subledger Reconciliation** | - | - | **R** | - | - | - | - | - | - | **A** | I | - | - | - | - | - | - | - | - | C | - | - | - | - |
| `s2p_001_spend_analysis_need_id` | **Spend Analysis & Need Identification** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **R** | - | - | I | - | - |
| `s2p_002_supplier_discovery_qualification` | **Supplier Discovery & Qualification** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **R** | - | - | I | - | - |
| `s2p_003_sourcing_rfx_auction` | **Strategic Sourcing & RFx Execution** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **R** | - | - | I | - | - |
| `s2p_004_contracting_sla_negotiation` | **Contracting & SLA Negotiation** | - | - | - | **R**, **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | - | - | - | I | - | - |
| `s2p_005_purchase_requisition_po` | **Purchase Requisition & PO Issuance** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **R** | - | - | I | - | - |
| `s2p_006_goods_services_receipt` | **Goods & Services Receipt Verification** | C | - | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | - | **R** | - | - | I | - | - |
| `s2p_007_invoice_verification_matching` | **Invoice 3-Way Matching & Exception Handling** | **R** | - | - | - | - | - | - | - | - | **A** | - | - | - | - | - | - | - | - | C | - | - | I | - | - |
| `s2p_008_payment_settlement_disbursement` | **Payment Settlement & Disbursement** | **R** | - | - | C | - | - | - | - | - | **A** | - | - | - | - | - | - | - | - | - | - | - | I | - | - |

---

## 2. Role Workload & Touchpoint Distribution

| Enterprise Role | Responsible (R) | Accountable (A) | Consulted (C) | Informed (I) | Total Touchpoints | Operational Load |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Accounts Payable Clerk** (`role_accounts_payable_clerk`) | 2 | 0 | 2 | 0 | **4** | 🟡 Moderate |
| **Attending Physician** (`role_attending_physician`) | 0 | 3 | 3 | 0 | **6** | 🔴 High (Key Dependency) |
| **Billing & Accounts Receivable Specialist** (`role_billing_specialist`) | 3 | 0 | 1 | 0 | **4** | 🔴 High (Key Dependency) |
| **Category Manager** (`role_category_manager`) | 1 | 6 | 1 | 0 | **8** | 🔴 High (Key Dependency) |
| **Compensation Analyst** (`role_compensation_analyst`) | 0 | 0 | 3 | 0 | **3** | 🟢 Low |
| **Healthcare Compliance & Privacy Officer** (`role_compliance_officer`) | 0 | 0 | 0 | 4 | **4** | 🟡 Moderate |
| **Financial Consolidation Specialist** (`role_consolidation_specialist`) | 3 | 0 | 1 | 0 | **4** | 🔴 High (Key Dependency) |
| **Credit & Risk Manager** (`role_credit_manager`) | 0 | 0 | 0 | 0 | **0** | 🟢 Low |
| **Enterprise Customer** (`role_customer`) | 0 | 0 | 0 | 0 | **0** | 🟢 Low |
| **Finance Controller** (`role_finance_controller`) | 0 | 8 | 5 | 2 | **15** | 🔴 High (Key Dependency) |
| **General Ledger Accountant** (`role_general_ledger_accountant`) | 2 | 0 | 2 | 2 | **6** | 🔴 High (Key Dependency) |
| **Hiring Manager** (`role_hiring_manager`) | 2 | 4 | 1 | 0 | **7** | 🔴 High (Key Dependency) |
| **HR Business Partner** (`role_hr_business_partner`) | 1 | 1 | 4 | 0 | **6** | 🔴 High (Key Dependency) |
| **Internal Auditor** (`role_internal_auditor`) | 0 | 0 | 1 | 4 | **5** | 🟡 Moderate |
| **Certified Medical Coder** (`role_medical_coder`) | 3 | 0 | 2 | 0 | **5** | 🔴 High (Key Dependency) |
| **Patient / Healthcare Consumer** (`role_patient`) | 0 | 0 | 3 | 3 | **6** | 🔴 High (Key Dependency) |
| **Patient Access Specialist** (`role_patient_access_specialist`) | 2 | 0 | 2 | 0 | **4** | 🟡 Moderate |
| **Payroll Specialist** (`role_payroll_specialist`) | 1 | 1 | 0 | 3 | **5** | 🟡 Moderate |
| **Procurement Specialist** (`role_procurement_specialist`) | 5 | 0 | 1 | 0 | **6** | 🔴 High (Key Dependency) |
| **Revenue Cycle Management Director** (`role_rcm_director`) | 0 | 7 | 1 | 1 | **9** | 🔴 High (Key Dependency) |
| **Sales Operations Specialist** (`role_sales_ops_specialist`) | 0 | 0 | 0 | 0 | **0** | 🟢 Low |
| **Supplier / Vendor** (`role_supplier`) | 0 | 0 | 0 | 8 | **8** | 🔴 High (Key Dependency) |
| **Talent Acquisition Specialist** (`role_talent_acquisition_specialist`) | 2 | 0 | 0 | 1 | **3** | 🟡 Moderate |
| **Triage & Bedside Registered Nurse** (`role_triage_nurse`) | 3 | 0 | 0 | 1 | **4** | 🔴 High (Key Dependency) |

---

## 3. Segregation of Duties (SoD) & Conflict Analysis

⚠️ **Potential Segregation of Duties (SoD) Overlaps Detected:**

- **Step `h2r_001_job_requisition_posting` (Job Requisition Definition & Posting)**: Role `role_hiring_manager` is listed as both Responsible and Accountable.
- **Step `h2r_004_payroll_benefits_enrollment` (Payroll & Benefits Enrollment Processing)**: Role `role_payroll_specialist` is listed as both Responsible and Accountable.
- **Step `h2r_005_performance_compensation_review` (Performance & Compensation Review)**: Role `role_hiring_manager` is listed as both Responsible and Accountable.
- **Step `h2r_006_separation_offboarding_settlement` (Separation, Offboarding & Final Settlement)**: Role `role_hr_business_partner` is listed as both Responsible and Accountable.
- **Step `s2p_004_contracting_sla_negotiation` (Contracting & SLA Negotiation)**: Role `role_category_manager` is listed as both Responsible and Accountable.

---

## 5. DACI Decision Authority Grid
# Enterprise DACI Decision Governance Matrix [ALL]

> **DACI Legend**: **D** = Driver (Orchestrates/Leads) | **A** = Approver (Sole Sign-off/Veto) | **C** = Contributor (Advises/Consulted) | **I** = Informed (Notified)

## 1. Value Chain Process DACI Grid

| Step ID | Process Step Name | Accounts Payable Clerk | Attending Physician | Billing & Accounts Receivable Specialist | Category Manager | Compensation Analyst | Healthcare Compliance & Privacy Officer | Financial Consolidation Specialist | Credit & Risk Manager | Enterprise Customer | Finance Controller | General Ledger Accountant | Hiring Manager | HR Business Partner | Internal Auditor | Certified Medical Coder | Patient / Healthcare Consumer | Patient Access Specialist | Payroll Specialist | Procurement Specialist | Revenue Cycle Management Director | Sales Operations Specialist | Supplier / Vendor | Talent Acquisition Specialist | Triage & Bedside Registered Nurse |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `h2r_001_job_requisition_posting` | **Job Requisition Definition & Posting** | - | - | - | - | C | - | - | - | - | - | - | **D**, **A** | C | - | - | - | - | - | - | - | - | - | I | - |
| `h2r_002_candidate_screening_interview` | **Candidate Screening & Interview Execution** | - | - | - | - | - | - | - | - | - | - | - | **A** | C | - | - | - | - | - | - | - | - | - | **D** | - |
| `h2r_003_offer_letter_onboarding` | **Offer Letter Generation & Employee Onboarding** | - | - | - | - | C | - | - | - | - | - | - | **A** | - | - | - | - | - | I | - | - | - | - | **D** | - |
| `h2r_004_payroll_benefits_enrollment` | **Payroll & Benefits Enrollment Processing** | - | - | - | - | - | - | - | - | - | I | - | - | C | - | - | - | - | **D**, **A** | - | - | - | - | - | - |
| `h2r_005_performance_compensation_review` | **Performance & Compensation Review** | - | - | - | - | C | - | - | - | - | - | - | **D**, **A** | C | - | - | - | - | I | - | - | - | - | - | - |
| `h2r_006_separation_offboarding_settlement` | **Separation, Offboarding & Final Settlement** | - | - | - | - | - | - | - | - | - | - | - | C | **D**, **A** | - | - | - | - | I | - | - | - | - | - | - |
| `p2d_001_patient_registration_scheduling` | **Patient Registration & Scheduling** | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | C | **D** | - | - | **A** | - | - | - | I |
| `p2d_002_insurance_verification_prior_auth` | **Insurance Verification & Prior Authorization** | - | C | - | - | - | - | - | - | - | - | - | - | - | - | - | I | **D** | - | - | **A** | - | - | - | - |
| `p2d_003_clinical_admission_triage` | **Clinical Admission & Triage** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | I | C | - | - | - | - | - | - | **D** |
| `p2d_004_care_delivery_order_execution` | **Care Delivery & Order Execution** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | C | I | - | - | - | - | - | - | - | **D** |
| `p2d_005_discharge_planning_transition` | **Discharge Planning & Care Transition** | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | C | - | - | - | I | - | - | - | **D** |
| `r2r_001_journal_entry_recording` | **General Ledger Journal Recording & Subledger Ingestion** | C | - | C | - | - | - | - | - | - | **A** | **D** | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_002_intercompany_reconciliation` | **Intercompany Transaction Matching & Elimination** | - | - | - | - | - | - | **D** | - | - | **A** | C | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_003_balance_sheet_substantiation` | **Balance Sheet Account Substantiation & Reconciliation** | - | - | - | - | - | - | C | - | - | **A** | **D** | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_004_financial_close_consolidation` | **Financial Close Orchestration & Group Consolidation** | - | - | - | - | - | - | **D** | - | - | **A** | C | - | - | I | - | - | - | - | - | - | - | - | - | - |
| `r2r_005_statutory_financial_reporting` | **Statutory, Tax & Management Financial Reporting** | - | - | - | - | - | - | **D** | - | - | **A** | I | - | - | C | - | - | - | - | - | - | - | - | - | - |
| `rcm_001_charge_capture_coding` | **Charge Capture & Medical Coding** | - | C | - | - | - | I | - | - | - | - | - | - | - | - | **D** | - | - | - | - | **A** | - | - | - | - |
| `rcm_002_claim_scrubbing_submission` | **Claim Scrubbing & Clearinghouse Submission** | - | - | - | - | - | I | - | - | - | - | - | - | - | - | **D** | - | C | - | - | **A** | - | - | - | - |
| `rcm_003_payer_adjudication_remittance` | **Payer Adjudication & Remittance** | - | - | **D** | - | - | - | - | - | - | I | - | - | - | - | C | - | - | - | - | **A** | - | - | - | - |
| `rcm_004_denial_management_appeals` | **Denial Management & Appeals** | - | C | - | - | - | I | - | - | - | - | - | - | - | - | **D** | - | - | - | - | **A** | - | - | - | - |
| `rcm_005_patient_billing_collections` | **Patient Billing & Collections** | - | - | **D** | - | - | I | - | - | - | - | - | - | - | - | - | C | - | - | - | **A** | - | - | - | - |
| `rcm_006_cash_posting_reconciliation` | **Cash Posting & Subledger Reconciliation** | - | - | **D** | - | - | - | - | - | - | **A** | I | - | - | - | - | - | - | - | - | C | - | - | - | - |
| `s2p_001_spend_analysis_need_id` | **Spend Analysis & Need Identification** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **D** | - | - | I | - | - |
| `s2p_002_supplier_discovery_qualification` | **Supplier Discovery & Qualification** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **D** | - | - | I | - | - |
| `s2p_003_sourcing_rfx_auction` | **Strategic Sourcing & RFx Execution** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **D** | - | - | I | - | - |
| `s2p_004_contracting_sla_negotiation` | **Contracting & SLA Negotiation** | - | - | - | **D**, **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | - | - | - | I | - | - |
| `s2p_005_purchase_requisition_po` | **Purchase Requisition & PO Issuance** | - | - | - | **A** | - | - | - | - | - | C | - | - | - | - | - | - | - | - | **D** | - | - | I | - | - |
| `s2p_006_goods_services_receipt` | **Goods & Services Receipt Verification** | C | - | - | **A** | - | - | - | - | - | - | - | - | - | - | - | - | - | - | **D** | - | - | I | - | - |
| `s2p_007_invoice_verification_matching` | **Invoice 3-Way Matching & Exception Handling** | **D** | - | - | - | - | - | - | - | - | **A** | - | - | - | - | - | - | - | - | C | - | - | I | - | - |
| `s2p_008_payment_settlement_disbursement` | **Payment Settlement & Disbursement** | **D** | - | - | C | - | - | - | - | - | **A** | - | - | - | - | - | - | - | - | - | - | - | I | - | - |

---

## 2. Decision Authority & Driver Distribution

| Enterprise Role | Driver (D) | Approver (A) | Contributor (C) | Informed (I) | Total Decision Touchpoints | Governance Weight |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Accounts Payable Clerk** (`role_accounts_payable_clerk`) | 2 | 0 | 2 | 0 | **4** | 🟡 Operational Authority |
| **Attending Physician** (`role_attending_physician`) | 0 | 3 | 3 | 0 | **6** | 🔴 Strategic Approver |
| **Billing & Accounts Receivable Specialist** (`role_billing_specialist`) | 3 | 0 | 1 | 0 | **4** | 🔵 Primary Driver |
| **Category Manager** (`role_category_manager`) | 1 | 6 | 1 | 0 | **8** | 🚨 Key-Person Risk (Concentrated Approver) |
| **Compensation Analyst** (`role_compensation_analyst`) | 0 | 0 | 3 | 0 | **3** | 🟢 Advisory |
| **Healthcare Compliance & Privacy Officer** (`role_compliance_officer`) | 0 | 0 | 0 | 4 | **4** | 🟢 Advisory |
| **Financial Consolidation Specialist** (`role_consolidation_specialist`) | 3 | 0 | 1 | 0 | **4** | 🔵 Primary Driver |
| **Credit & Risk Manager** (`role_credit_manager`) | 0 | 0 | 0 | 0 | **0** | 🟢 Advisory |
| **Enterprise Customer** (`role_customer`) | 0 | 0 | 0 | 0 | **0** | 🟢 Advisory |
| **Finance Controller** (`role_finance_controller`) | 0 | 8 | 5 | 2 | **15** | 🚨 Key-Person Risk (Concentrated Approver) |
| **General Ledger Accountant** (`role_general_ledger_accountant`) | 2 | 0 | 2 | 2 | **6** | 🟡 Operational Authority |
| **Hiring Manager** (`role_hiring_manager`) | 2 | 4 | 1 | 0 | **7** | 🔴 Strategic Approver |
| **HR Business Partner** (`role_hr_business_partner`) | 1 | 1 | 4 | 0 | **6** | 🟡 Operational Authority |
| **Internal Auditor** (`role_internal_auditor`) | 0 | 0 | 1 | 4 | **5** | 🟢 Advisory |
| **Certified Medical Coder** (`role_medical_coder`) | 3 | 0 | 2 | 0 | **5** | 🔵 Primary Driver |
| **Patient / Healthcare Consumer** (`role_patient`) | 0 | 0 | 3 | 3 | **6** | 🟢 Advisory |
| **Patient Access Specialist** (`role_patient_access_specialist`) | 2 | 0 | 2 | 0 | **4** | 🟡 Operational Authority |
| **Payroll Specialist** (`role_payroll_specialist`) | 1 | 1 | 0 | 3 | **5** | 🟡 Operational Authority |
| **Procurement Specialist** (`role_procurement_specialist`) | 5 | 0 | 1 | 0 | **6** | 🔵 Primary Driver |
| **Revenue Cycle Management Director** (`role_rcm_director`) | 0 | 7 | 1 | 1 | **9** | 🚨 Key-Person Risk (Concentrated Approver) |
| **Sales Operations Specialist** (`role_sales_ops_specialist`) | 0 | 0 | 0 | 0 | **0** | 🟢 Advisory |
| **Supplier / Vendor** (`role_supplier`) | 0 | 0 | 0 | 8 | **8** | 🟢 Advisory |
| **Talent Acquisition Specialist** (`role_talent_acquisition_specialist`) | 2 | 0 | 0 | 1 | **3** | 🟡 Operational Authority |
| **Triage & Bedside Registered Nurse** (`role_triage_nurse`) | 3 | 0 | 0 | 1 | **4** | 🔵 Primary Driver |

---

## 3. Decision Governance & Single-Approver Rule Analysis

✅ **Single Approver Rule Upheld!**
Every decision milestone has exactly one designated Approver (A), preventing consensus deadlock.


---

## 6. Organizational Structure & Operating Model Topology (hybrid)
```mermaid
flowchart TD
  classDef corpHub fill:#312e81,stroke:#818cf8,stroke-width:2px,color:#eef2ff,rx:10,ry:10;
  classDef gbsHub fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5,rx:8,ry:8;
  classDef funcDept fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f0f9ff,rx:8,ry:8;
  classDef spoke fill:#451a03,stroke:#fbbf24,stroke-width:2px,color:#fef3c7,rx:8,ry:8;
  classDef pod fill:#3b0764,stroke:#c084fc,stroke-width:2px,color:#faf5ff,rx:8,ry:8;
  classDef extUnit fill:#1f2937,stroke:#94a3b8,stroke-width:2px,stroke-dasharray: 4 4,color:#e2e8f0,rx:6,ry:6;

  org_corp_hq["<b>Corporate HQ &amp; Enterprise Risk Governance</b><br/><small>corporate_hub | Autonomy: HIGH</small><br/>Roles: 5 | R-Steps: 2 | DACI Approvals: 8"]:::corpHub
  org_gbs_shared_services["<b>Global Business Services (GBS) Hub</b><br/><small>shared_services_hub | Autonomy: MEDIUM</small><br/>Roles: 10 | R-Steps: 18 | DACI Approvals: 15"]:::gbsHub
  org_regional_ops_spokes["<b>Federated Operational Spokes (Plants / Hospitals / Branches)</b><br/><small>regional_spoke ×4 units | Autonomy: HIGH</small><br/>Roles: 3 | R-Steps: 8 | DACI Approvals: 4"]:::spoke
  org_commercial_matrix_pods["<b>Commercial &amp; Client Delivery Pods (Matrix Edge)</b><br/><small>delivery_pod ×3 units | Autonomy: HIGH</small><br/>Roles: 1 | R-Steps: 0 | DACI Approvals: 0"]:::pod
  org_external_partners["<b>External Counterparties &amp; Clients</b><br/><small>external | Autonomy: HIGH</small><br/>Roles: 5 | R-Steps: 2 | DACI Approvals: 3"]:::extUnit

  %% Reporting Lines (Solid = Direct, Dashed = Matrix Dotted-Line)
  org_corp_hq --> org_gbs_shared_services
  org_corp_hq --> org_regional_ops_spokes
  org_corp_hq --> org_commercial_matrix_pods
  org_gbs_shared_services -. Matrix Dotted-Line .-> org_commercial_matrix_pods

  %% Operational Process Handoffs Across Units
  org_corp_hq == 2 handoff(s) ==> org_gbs_shared_services
  org_gbs_shared_services == 5 handoff(s) ==> org_corp_hq
  org_gbs_shared_services == 3 handoff(s) ==> org_regional_ops_spokes
  org_regional_ops_spokes == 4 handoff(s) ==> org_gbs_shared_services
```

# Enterprise Organizational Structure & Operating Model Analysis [Healthcare Provider & Clinical Systems]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 16 (55.2%) | 2 (6.7%) | 100.0% | 11 (11 hops) | 100.0% | 0 | +90.0h / +$128 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 10 (34.5%) | 20 (66.7%) | 76.7% | 0 (0 hops) | 64.3% | 2 | +90.0h / +$140 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 11 (37.9%) | 2 (6.7%) | 40.0% | 0 (0 hops) | 28.6% | 1 | +12.0h / +$110 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 14 (48.3%) | 7 (23.3%) | 85.2% | 0 (0 hops) | 82.1% | 0 | +27.3h / +$126 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 5 | 2 | 8 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 10 | 18 | 15 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 3 | 8 | 4 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 1 | 0 | 0 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 5 | 2 | 3 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_rcm_clearinghouse`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_rcm_clearinghouse'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
