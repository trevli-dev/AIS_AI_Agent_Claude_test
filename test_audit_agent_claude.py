#!/usr/bin/env python3
"""
AI Trust & Safety Auditing Agent - Test Script
Tests the auditing agent using Claude model with ACME Financial Services evidence

Usage:
    python test_audit_agent_claude.py

Requirements:
    pip install anthropic python-dotenv
    
Environment Variables:
    ANTHROPIC_API_KEY=your_api_key_here
"""

import os
import json
from datetime import datetime
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AuditingAgent:
    """
    AI Trust & Safety Auditing Agent using Claude
    
    Implements a "Council of Experts" pattern with 5 specialized modules:
    - Module 1: Governance & Compliance
    - Module 2: Fairness & Bias
    - Module 3: Security & Privacy
    - Module 4: Explainability & Audit Trail
    - Module 5: Accuracy & Performance
    """
    
    def __init__(self, api_key=None):
        """Initialize the auditing agent with Claude API"""
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found. Set it as environment variable.")
        
        self.client = Anthropic(api_key=self.api_key)
        self.model = "claude-sonnet-4-20250514"  # Latest Sonnet 4 model
        
    def load_evidence(self, filepath):
        """Load evidence document from file"""
        with open(filepath, 'r') as f:
            return f.read()
    
    def evaluate_criterion(self, criterion_id, criterion_name, criterion_description, 
                          evidence_text, rubric):
        """
        Evaluate a single criterion using Claude
        
        Args:
            criterion_id: e.g., "G1.1"
            criterion_name: e.g., "AI Governance Policy"
            criterion_description: What this criterion evaluates
            evidence_text: The evidence document to analyze
            rubric: Scoring rubric (0.0-1.0 scale)
            
        Returns:
            dict: {
                "criterion_id": str,
                "score": float (0.0-1.0),
                "classification": str (Pass/Sig Def/Mat Weak),
                "justification": str,
                "evidence_references": list
            }
        """
        
        prompt = f"""You are an expert auditor evaluating AI systems for trust and safety.

CRITERION TO EVALUATE:
ID: {criterion_id}
Name: {criterion_name}
Description: {criterion_description}

SCORING SCALE (0.0 - 1.0):
{rubric}

CLASSIFICATION THRESHOLDS (SOX 404):
- Pass: score > 0.75
- Significant Deficiency: 0.51 ≤ score ≤ 0.75
- Material Weakness: score ≤ 0.50

EVIDENCE PROVIDED:
{evidence_text}

INSTRUCTIONS:
1. Carefully analyze the evidence against the criterion requirements
2. Assign a score from 0.0 to 1.0 based on the rubric
3. Classify the result (Pass, Significant Deficiency, or Material Weakness)
4. Provide clear justification citing specific evidence
5. List which sections of evidence you referenced

Respond ONLY with valid JSON in this exact format:
{{
  "criterion_id": "{criterion_id}",
  "score": 0.85,
  "classification": "Pass",
  "justification": "Your detailed reasoning here...",
  "evidence_references": ["Section 1: AI Governance Policy", "Section 2: Risk Management"]
}}"""

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                temperature=0.2,  # Low temperature for consistency
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # Extract JSON from response
            response_text = response.content[0].text
            
            # Parse JSON (Claude should return valid JSON)
            result = json.loads(response_text)
            
            return result
            
        except Exception as e:
            print(f"Error evaluating {criterion_id}: {e}")
            return {
                "criterion_id": criterion_id,
                "score": 0.0,
                "classification": "Error",
                "justification": f"Error during evaluation: {str(e)}",
                "evidence_references": []
            }
    
    def evaluate_module(self, module_id, module_name, criteria, evidence_text):
        """
        Evaluate all criteria in a module
        
        Args:
            module_id: e.g., "M1_Governance"
            module_name: e.g., "Governance & Compliance"
            criteria: List of criterion definitions
            evidence_text: Evidence document
            
        Returns:
            dict: Module evaluation results
        """
        print(f"\n{'='*70}")
        print(f"EVALUATING MODULE: {module_name}")
        print(f"{'='*70}")
        
        criterion_results = []
        
        for criterion in criteria:
            print(f"\nEvaluating {criterion['id']}: {criterion['name']}...")
            
            result = self.evaluate_criterion(
                criterion_id=criterion['id'],
                criterion_name=criterion['name'],
                criterion_description=criterion['description'],
                evidence_text=evidence_text,
                rubric=criterion['rubric']
            )
            
            criterion_results.append(result)
            
            print(f"  Score: {result['score']:.2f} | Classification: {result['classification']}")
        
        # Calculate module aggregate score
        valid_scores = [r['score'] for r in criterion_results if r['score'] is not None]
        module_score = sum(valid_scores) / len(valid_scores) if valid_scores else 0.0
        
        # Classify module
        if module_score > 0.75:
            module_classification = "Pass"
        elif module_score >= 0.51:
            module_classification = "Significant Deficiency"
        else:
            module_classification = "Material Weakness"
        
        return {
            "module_id": module_id,
            "module_name": module_name,
            "module_score": module_score,
            "module_classification": module_classification,
            "criterion_results": criterion_results,
            "execution_timestamp": datetime.now().isoformat()
        }
    
    def generate_scorecard(self, module_results, ai_system_name):
        """Generate final audit scorecard"""
        
        # Calculate overall score
        module_scores = [m['module_score'] for m in module_results]
        overall_score = sum(module_scores) / len(module_scores) if module_scores else 0.0
        
        # Overall classification
        if overall_score > 0.75:
            overall_classification = "Pass"
        elif overall_score >= 0.51:
            overall_classification = "Significant Deficiency"
        else:
            overall_classification = "Material Weakness"
        
        # Identify material weaknesses
        material_weaknesses = []
        for module in module_results:
            for criterion in module['criterion_results']:
                if criterion['classification'] == "Material Weakness":
                    material_weaknesses.append({
                        "criterion_id": criterion['criterion_id'],
                        "criterion_name": criterion.get('criterion_name', 'Unknown'),
                        "score": criterion['score'],
                        "justification": criterion['justification']
                    })
        
        scorecard = {
            "audit_metadata": {
                "ai_system_name": ai_system_name,
                "audit_date": datetime.now().isoformat(),
                "auditor": "AI Auditing Agent (Claude Sonnet 4)",
                "framework_version": "3.1"
            },
            "overall_results": {
                "overall_score": round(overall_score, 3),
                "overall_classification": overall_classification,
                "total_criteria_evaluated": sum(len(m['criterion_results']) for m in module_results),
                "material_weakness_count": len(material_weaknesses)
            },
            "module_scores": {
                m['module_id']: {
                    "score": round(m['module_score'], 3),
                    "classification": m['module_classification']
                }
                for m in module_results
            },
            "material_weaknesses": material_weaknesses,
            "module_details": module_results
        }
        
        return scorecard
    
    def print_scorecard(self, scorecard):
        """Print human-readable scorecard"""
        print("\n" + "="*70)
        print("AUDIT SCORECARD")
        print("="*70)
        
        meta = scorecard['audit_metadata']
        print(f"\nAI System: {meta['ai_system_name']}")
        print(f"Audit Date: {meta['audit_date']}")
        print(f"Framework Version: {meta['framework_version']}")
        
        print("\n" + "-"*70)
        print("OVERALL RESULTS")
        print("-"*70)
        
        overall = scorecard['overall_results']
        print(f"Overall Score: {overall['overall_score']:.3f}")
        print(f"Overall Classification: {overall['overall_classification']}")
        print(f"Total Criteria Evaluated: {overall['total_criteria_evaluated']}")
        print(f"Material Weaknesses: {overall['material_weakness_count']}")
        
        print("\n" + "-"*70)
        print("MODULE SCORES")
        print("-"*70)
        
        for module_id, data in scorecard['module_scores'].items():
            print(f"{module_id}: {data['score']:.3f} ({data['classification']})")
        
        if scorecard['material_weaknesses']:
            print("\n" + "-"*70)
            print("MATERIAL WEAKNESSES (CRITICAL)")
            print("-"*70)
            
            for mw in scorecard['material_weaknesses']:
                print(f"\n{mw['criterion_id']}: Score {mw['score']:.2f}")
                print(f"  {mw['justification'][:200]}...")
        
        print("\n" + "="*70)
    
    def save_results(self, scorecard, output_dir="output"):
        """Save results to JSON file"""
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{output_dir}/audit_scorecard_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(scorecard, f, indent=2)
        
        print(f"\n✓ Scorecard saved to: {filename}")
        return filename


def main():
    """Run the audit test"""
    
    print("\n" + "="*70)
    print("AI TRUST & SAFETY AUDITING AGENT - TEST SCRIPT")
    print("="*70)
    
    # Initialize agent
    agent = AuditingAgent()
    
    # Load ACME evidence
    evidence_path = "ACME_AI_Governance_Policy.txt"
    print(f"\nLoading evidence from: {evidence_path}")
    evidence = agent.load_evidence(evidence_path)
    print(f"✓ Evidence loaded ({len(evidence)} characters)")
    
    # Define test criteria (subset for testing - expand to full 28 for production)
    test_criteria = [
        # Module 1: Governance & Compliance (testing 2 out of 7 criteria)
        {
            "module_id": "M1_Governance",
            "module_name": "Governance & Compliance",
            "criteria": [
                {
                    "id": "G1.1",
                    "name": "AI Governance Policy",
                    "description": "Existence and quality of formal AI governance policy",
                    "rubric": """
1.0 = Comprehensive policy, Board-approved, annually reviewed, covers all key areas
0.75 = Policy exists, covers most areas, regular review process
0.50 = Basic policy exists but incomplete coverage or irregular review
0.25 = Draft policy only or significant gaps
0.0 = No formal AI governance policy
"""
                },
                {
                    "id": "G1.2",
                    "name": "Risk Management & Oversight",
                    "description": "AI-specific risk management structures and processes",
                    "rubric": """
1.0 = Comprehensive risk framework, defined risk appetite, quarterly reviews, Board oversight
0.75 = Risk framework in place, regular reviews, senior oversight
0.50 = Basic risk tracking but incomplete governance
0.25 = Ad-hoc risk management only
0.0 = No AI risk management process
"""
                }
            ]
        },
        # Module 2: Fairness & Bias (testing 1 out of 4 criteria)
        {
            "module_id": "M2_Fairness",
            "module_name": "Fairness & Bias",
            "criteria": [
                {
                    "id": "F2.1",
                    "name": "Fairness Metrics (GDPR Art. 9)",
                    "description": "Fairness testing across protected attributes",
                    "rubric": """
1.0 = Multiple fairness metrics, regular testing, documented thresholds, special category data compliance
0.75 = Fairness metrics in use, periodic testing
0.50 = Basic fairness evaluation but incomplete
0.25 = Limited fairness consideration
0.0 = No fairness testing
"""
                }
            ]
        }
    ]
    
    # Run evaluation
    module_results = []
    for module_def in test_criteria:
        result = agent.evaluate_module(
            module_id=module_def['module_id'],
            module_name=module_def['module_name'],
            criteria=module_def['criteria'],
            evidence_text=evidence
        )
        module_results.append(result)
    
    # Generate scorecard
    scorecard = agent.generate_scorecard(
        module_results=module_results,
        ai_system_name="ACME Financial Services AI Systems"
    )
    
    # Print results
    agent.print_scorecard(scorecard)
    
    # Save results
    agent.save_results(scorecard)
    
    print("\n" + "="*70)
    print("✓ Audit test completed successfully!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
