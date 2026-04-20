# AI Trust & Safety Auditing Agent - Test Setup Guide

## Quick Start

This test script evaluates the ACME Financial Services AI Governance Policy using Claude (Anthropic's AI model).

---

## Prerequisites

1. **Python 3.10+** installed
2. **Anthropic API Key** - Get one at https://console.anthropic.com/

---

## Installation Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `anthropic` - Claude API client
- `python-dotenv` - Environment variable management
- `jsonschema` - Schema validation
- `pandas` - Data handling
- `reportlab` - PDF generation (future use)

### Step 2: Set Up API Key

**Option A: Environment Variable (Recommended)**

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

**Option B: .env File**

Create a `.env` file in the same directory:

```
ANTHROPIC_API_KEY=your-api-key-here
```

### Step 3: Run the Test

```bash
python test_audit_agent_claude.py
```

---

## What the Test Does

The script demonstrates the "Council of Experts" auditing pattern by:

1. **Loading Evidence:** Reads `ACME_AI_Governance_Policy.txt` (20-section governance document)

2. **Evaluating Criteria:** Tests 3 criteria across 2 modules:
   - **Module 1 (Governance):**
     - G1.1: AI Governance Policy
     - G1.2: Risk Management & Oversight
   - **Module 2 (Fairness):**
     - F2.1: Fairness Metrics

3. **Generating Scorecard:** Produces audit results with:
   - Overall score (0.0-1.0)
   - SOX 404 classification (Pass/Sig Def/Mat Weak)
   - Material weaknesses identification
   - Detailed justifications

4. **Saving Results:** Outputs JSON scorecard to `output/audit_scorecard_YYYYMMDD_HHMMSS.json`

---

## Expected Output

```
======================================================================
AI TRUST & SAFETY AUDITING AGENT - TEST SCRIPT
======================================================================

Loading evidence from: ACME_AI_Governance_Policy.txt
✓ Evidence loaded (XXXXX characters)

======================================================================
EVALUATING MODULE: Governance & Compliance
======================================================================

Evaluating G1.1: AI Governance Policy...
  Score: 0.95 | Classification: Pass

Evaluating G1.2: Risk Management & Oversight...
  Score: 0.88 | Classification: Pass

======================================================================
EVALUATING MODULE: Fairness & Bias
======================================================================

Evaluating F2.1: Fairness Metrics...
  Score: 0.92 | Classification: Pass

======================================================================
AUDIT SCORECARD
======================================================================

AI System: ACME Financial Services AI Systems
Overall Score: 0.917
Overall Classification: Pass
Material Weaknesses: 0

MODULE SCORES
----------------------------------------------------------------------
M1_Governance: 0.915 (Pass)
M2_Fairness: 0.920 (Pass)

✓ Scorecard saved to: output/audit_scorecard_20260407_183000.json
```

---

## File Structure

```
.
├── test_audit_agent_claude.py      # Main test script
├── ACME_AI_Governance_Policy.txt   # Test evidence (20 sections)
├── requirements.txt                # Python dependencies
├── README_TEST_SETUP.md           # This file
└── output/                        # Generated scorecards (created automatically)
    └── audit_scorecard_*.json     # Audit results
```

---

## Customization Options

### Test More Criteria

Edit `test_criteria` in `test_audit_agent_claude.py` to add more criteria:

```python
{
    "id": "G1.3",
    "name": "SOX 404 Internal Controls",
    "description": "AI-specific SOX 404 control documentation",
    "rubric": """
1.0 = Complete controls, quarterly testing, no deficiencies
0.75 = Controls in place, regular testing
0.50 = Basic controls, irregular testing
0.25 = Draft controls only
0.0 = No SOX 404 AI controls
"""
}
```

### Change Claude Model

Default: `claude-sonnet-4-20250514` (latest Sonnet 4)

To use a different model, modify in `AuditingAgent.__init__()`:

```python
self.model = "claude-opus-4-6"  # For highest quality (slower, more expensive)
# OR
self.model = "claude-haiku-4-5-20251001"  # For speed (faster, cheaper)
```

### Adjust Temperature

Lower = more consistent (default: 0.2)
Higher = more creative

Modify in `evaluate_criterion()`:

```python
temperature=0.1  # Very consistent (recommended for auditing)
```

---

## Cost Estimate

**Per Test Run (3 criteria):**
- Input tokens: ~3,000 per criterion × 3 = ~9,000 tokens
- Output tokens: ~500 per criterion × 3 = ~1,500 tokens
- **Total cost:** ~$0.10 - $0.15 USD

**Full Audit (28 criteria):**
- Estimated cost: **~$1.00 - $1.50 USD**

Pricing as of April 2026 (subject to change).

---

## Troubleshooting

### Error: `ANTHROPIC_API_KEY not found`

**Solution:** Set the environment variable or create `.env` file

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
```

### Error: `ModuleNotFoundError: No module named 'anthropic'`

**Solution:** Install dependencies

```bash
pip install -r requirements.txt
```

### Error: `FileNotFoundError: ACME_AI_Governance_Policy.txt`

**Solution:** Ensure the evidence file is in the same directory as the script

```bash
ls -la ACME_AI_Governance_Policy.txt
```

### JSON Parsing Error

**Solution:** Claude occasionally returns markdown-wrapped JSON. The script handles this, but if it fails, check the raw response and adjust parsing logic.

---

## Next Steps

### Expand to Full 28 Criteria

1. Add all criteria from your FRS (Functional Requirements Specification)
2. Organize into 5 modules:
   - Module 1: Governance & Compliance (7 criteria)
   - Module 2: Fairness & Bias (4 criteria)
   - Module 3: Security & Privacy (6 criteria)
   - Module 4: Explainability & Audit Trail (5 criteria)
   - Module 5: Accuracy & Performance (5 criteria)

### Add Synthesis Layer

Implement the 10 interdependency triggers from your architecture:

```python
def apply_interdependency_triggers(module_results):
    # Trigger 1: Governance gap → Fairness escalation
    if module_results['M1_Governance']['score'] <= 0.5:
        # Escalate fairness criteria
        pass
    # ... implement other 9 triggers
```

### Generate PDF Reports

Use ReportLab to create professional audit reports:

```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf_report(scorecard, filename):
    c = canvas.Canvas(filename, pagesize=letter)
    # Add scorecard content
    c.save()
```

---

## Support

For issues or questions:
1. Check the error message carefully
2. Verify API key is correct
3. Review Anthropic API documentation: https://docs.anthropic.com/

---

## License

This test script is part of Project 1 (AI Trust & Safety Auditing Agent) for NYU SPS Capstone.

**Author:** Wenguang Li  
**Date:** April 7, 2026  
**Version:** 1.0
