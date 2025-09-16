"""
CRAMMERS Assessment Engine - Remember Level Demo Script
Demonstrates the complete functionality of the Remember level implementation
"""

import json
import requests
import time
import uuid
from typing import Dict, Any


class CRAMMERSDemo:
    """Demo client for CRAMMERS Assessment Engine"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.api_base = f"{base_url}/api/v1"
    
    def check_health(self) -> bool:
        """Check if the service is running"""
        try:
            response = requests.get(f"{self.base_url}/health")
            return response.status_code == 200
        except Exception as e:
            print(f"Health check failed: {e}")
            return False
    
    def create_assessment(self, title: str, assessment_type: str = "quiz") -> str:
        """Create a new assessment and return its ID"""
        data = {
            "title": title,
            "assessment_type": assessment_type
        }
        
        response = requests.post(f"{self.api_base}/assessments/", json=data)
        if response.status_code == 201:
            assessment_id = response.json()["assessment_id"]
            print(f"✓ Created assessment: {title} (ID: {assessment_id})")
            return assessment_id
        else:
            print(f"✗ Failed to create assessment: {response.text}")
            return None
    
    def add_remember_question(self, assessment_id: str, concept_id: str, 
                             prompt: str, choices: list, correct_choice: str) -> str:
        """Add a Remember level multiple choice question to an assessment"""
        question_data = {
            "learning_concept_id": concept_id,
            "bloom_level": "Remember",
            "question_data": {
                "questionType": "multiple-choice",
                "prompt": prompt,
                "choices": [{"id": choice["id"], "content": choice["content"]} for choice in choices],
                "correctChoiceId": correct_choice
            }
        }
        
        response = requests.post(f"{self.api_base}/assessments/{assessment_id}/items", json=question_data)
        if response.status_code == 201:
            item_id = response.json()["item_id"]
            print(f"  ✓ Added question: {prompt[:50]}... (ID: {item_id})")
            return item_id
        else:
            print(f"  ✗ Failed to add question: {response.text}")
            return None
    
    def submit_answers(self, assessment_id: str, answers: list) -> str:
        """Submit answers to an assessment"""
        submission_data = {
            "assessmentId": assessment_id,
            "answers": answers
        }
        
        response = requests.post(f"{self.api_base}/submissions/", json=submission_data)
        if response.status_code == 202:
            submission_id = response.json()["submission_id"]
            print(f"✓ Submitted answers (Submission ID: {submission_id})")
            print("  Processing answers asynchronously...")
            return submission_id
        else:
            print(f"✗ Failed to submit answers: {response.text}")
            return None
    
    def get_submission_results(self, submission_id: str, max_wait: int = 10) -> Dict[str, Any]:
        """Get submission results, waiting for completion if necessary"""
        for attempt in range(max_wait):
            response = requests.get(f"{self.api_base}/submissions/{submission_id}")
            if response.status_code == 200:
                result = response.json()
                if result["status"] == "completed":
                    return result
                elif result["status"] == "error":
                    print(f"✗ Grading failed with error")
                    return result
                else:
                    print(f"  Waiting for grading to complete... ({attempt + 1}/{max_wait})")
                    time.sleep(1)
            else:
                print(f"✗ Failed to get submission results: {response.text}")
                return None
        
        print(f"✗ Timeout waiting for grading to complete")
        return None
    
    def print_results(self, results: Dict[str, Any]):
        """Print formatted results"""
        if not results:
            return
        
        print("\n" + "="*60)
        print("GRADING RESULTS")
        print("="*60)
        print(f"Status: {results['status']}")
        print(f"Score: {results.get('score', 'N/A')}%")
        print(f"Mastery Achieved: {'Yes' if results.get('is_mastered') else 'No'}")
        print(f"Submitted: {results['submitted_at']}")
        if results.get('graded_at'):
            print(f"Graded: {results['graded_at']}")
        print("="*60)


def run_remember_level_demo():
    """Run a comprehensive demo of Remember level functionality"""
    
    demo = CRAMMERSDemo()
    
    print("CRAMMERS Assessment Engine - Remember Level Demo")
    print("=" * 60)
    
    # Check service health
    print("1. Checking service health...")
    if not demo.check_health():
        print("✗ Service is not running. Please start the service first.")
        return
    print("✓ Service is healthy\n")
    
    # Create assessment
    print("2. Creating a Remember Level Assessment...")
    assessment_id = demo.create_assessment("World Knowledge Quiz - Remember Level")
    if not assessment_id:
        return
    print()
    
    # Add Remember level questions
    print("3. Adding Remember Level Questions...")
    
    questions = [
        {
            "concept": "world-capitals",
            "prompt": "What is the capital of France?",
            "choices": [
                {"id": "A", "content": "London"},
                {"id": "B", "content": "Berlin"},
                {"id": "C", "content": "Paris"},
                {"id": "D", "content": "Madrid"}
            ],
            "correct": "C"
        },
        {
            "concept": "basic-math",
            "prompt": "What is 7 × 8?",
            "choices": [
                {"id": "A", "content": "54"},
                {"id": "B", "content": "56"},
                {"id": "C", "content": "58"},
                {"id": "D", "content": "60"}
            ],
            "correct": "B"
        },
        {
            "concept": "science-facts",
            "prompt": "What is the chemical symbol for water?",
            "choices": [
                {"id": "A", "content": "H2O"},
                {"id": "B", "content": "CO2"},
                {"id": "C", "content": "O2"},
                {"id": "D", "content": "H2"}
            ],
            "correct": "A"
        },
        {
            "concept": "history-dates",
            "prompt": "In which year did World War II end?",
            "choices": [
                {"id": "A", "content": "1944"},
                {"id": "B", "content": "1945"},
                {"id": "C", "content": "1946"},
                {"id": "D", "content": "1947"}
            ],
            "correct": "B"
        }
    ]
    
    question_items = []
    for q in questions:
        item_id = demo.add_remember_question(
            assessment_id, q["concept"], q["prompt"], q["choices"], q["correct"]
        )
        if item_id:
            question_items.append({"id": item_id, "correct": q["correct"]})
    
    if not question_items:
        print("✗ Failed to add questions")
        return
    
    print()
    
    # Scenario 1: Perfect Score (100% - Mastery Achieved)
    print("4. Testing Scenario 1: Perfect Score (All Correct Answers)")
    perfect_answers = [
        {"itemId": item["id"], "response": item["correct"]} 
        for item in question_items
    ]
    
    submission_id = demo.submit_answers(assessment_id, perfect_answers)
    if submission_id:
        results = demo.get_submission_results(submission_id)
        demo.print_results(results)
    
    print("\n" + "-"*60 + "\n")
    
    # Scenario 2: Partial Score (50% - Below Mastery)
    print("5. Testing Scenario 2: Partial Score (50% Correct)")
    partial_answers = [
        {"itemId": question_items[0]["id"], "response": question_items[0]["correct"]},  # Correct
        {"itemId": question_items[1]["id"], "response": "A"},  # Incorrect
        {"itemId": question_items[2]["id"], "response": question_items[2]["correct"]},  # Correct
        {"itemId": question_items[3]["id"], "response": "A"},  # Incorrect
    ]
    
    submission_id = demo.submit_answers(assessment_id, partial_answers)
    if submission_id:
        results = demo.get_submission_results(submission_id)
        demo.print_results(results)
    
    print("\n" + "-"*60 + "\n")
    
    # Scenario 3: Zero Score (0% - No Mastery)
    print("6. Testing Scenario 3: Zero Score (All Incorrect)")
    wrong_answers = [
        {"itemId": item["id"], "response": "A" if item["correct"] != "A" else "B"} 
        for item in question_items
    ]
    
    submission_id = demo.submit_answers(assessment_id, wrong_answers)
    if submission_id:
        results = demo.get_submission_results(submission_id)
        demo.print_results(results)
    
    print("\n" + "="*60)
    print("Remember Level Demo Complete!")
    print("="*60)
    print("\nKey Features Demonstrated:")
    print("✓ Exact match validation for multiple choice questions")
    print("✓ Asynchronous grading with 202 Accepted responses")
    print("✓ Score calculation as percentage of correct answers")
    print("✓ Mastery determination based on 90% threshold")
    print("✓ Strategy pattern implementation for Bloom's taxonomy")
    print("✓ Complete API workflow: Create → Add Items → Submit → Grade")


if __name__ == "__main__":
    try:
        run_remember_level_demo()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user")
    except Exception as e:
        print(f"\n✗ Demo failed with error: {e}")