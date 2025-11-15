"""
Unit Tests for Diagnostic Test Probability Calculator

This test suite includes:
- 3+ normal test cases covering typical clinical scenarios
- 3+ edge test cases covering boundary conditions
- Input validation tests
- Calculation accuracy tests

"""

import unittest
from diagnostic_calculator import DiagnosticCalculator


class TestDiagnosticCalculator(unittest.TestCase):
    """Test suite for DiagnosticCalculator class"""
    
    # ========================================================================
    # NORMAL TEST CASES - Typical Clinical Scenarios
    # ========================================================================
    
    def test_normal_case_1_common_disease_high_accuracy(self):
        """
        Test Case 1: Common disease with high sensitivity and specificity
        
        Scenario: Moderately common disease (10% prevalence) with excellent test
        Expected: Positive test ~51%, Negative test ~0.6%
        """
        calculator = DiagnosticCalculator(
            prevalence=10.0,
            sensitivity=95.0,
            specificity=90.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # Expected calculations:
        # P(Test+) = (0.95 × 0.10) + (0.10 × 0.90) = 0.185
        # P(Disease|Test+) = (0.95 × 0.10) / 0.185 = 0.5135 = 51.35%
        # P(Disease|Test-) = (0.05 × 0.10) / 0.815 = 0.0061 = 0.61%
        
        self.assertAlmostEqual(pos_prob, 51.35, places=2,
                              msg="Positive test probability should be ~51.35%")
        self.assertAlmostEqual(neg_prob, 0.61, places=2,
                              msg="Negative test probability should be ~0.61%")
        
        print("\n✓ Test 1 PASSED: Common disease with high accuracy")
        print(f"  Positive test: {pos_prob:.2f}% (expected ~51.35%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected ~0.61%)")
    
    def test_normal_case_2_rare_disease_perfect_sensitivity(self):
        """
        Test Case 2: Rare disease with perfect sensitivity, high specificity
        
        Scenario: Rare disease (1% prevalence), 100% sensitivity, 95% specificity
        Expected: Positive test ~16.8%, Negative test 0%
        """
        calculator = DiagnosticCalculator(
            prevalence=1.0,
            sensitivity=100.0,
            specificity=95.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # Expected calculations:
        # P(Test+) = (1.00 × 0.01) + (0.05 × 0.99) = 0.0595
        # P(Disease|Test+) = (1.00 × 0.01) / 0.0595 = 0.1681 = 16.81%
        # P(Disease|Test-) = (0.00 × 0.01) / 0.9405 = 0.00%
        
        self.assertAlmostEqual(pos_prob, 16.81, places=2,
                              msg="Positive test probability should be ~16.81%")
        self.assertAlmostEqual(neg_prob, 0.0, places=2,
                              msg="Negative test probability should be 0%")
        
        print("\n✓ Test 2 PASSED: Rare disease with perfect sensitivity")
        print(f"  Positive test: {pos_prob:.2f}% (expected ~16.81%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected 0.00%)")
    
    def test_normal_case_3_moderate_prevalence_moderate_test(self):
        """
        Test Case 3: Moderate prevalence with moderate test performance
        
        Scenario: Common disease (30%), moderate sensitivity (80%), moderate specificity (85%)
        Expected: Positive test ~69.6%, Negative test ~9.2%
        """
        calculator = DiagnosticCalculator(
            prevalence=30.0,
            sensitivity=80.0,
            specificity=85.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # Expected calculations:
        # P(Test+) = (0.80 × 0.30) + (0.15 × 0.70) = 0.345
        # P(Disease|Test+) = (0.80 × 0.30) / 0.345 = 0.6957 = 69.57%
        # P(Disease|Test-) = (0.20 × 0.30) / 0.655 = 0.0916 = 9.16%
        
        self.assertAlmostEqual(pos_prob, 69.57, places=1,
                              msg="Positive test probability should be ~69.57%")
        self.assertAlmostEqual(neg_prob, 9.16, places=1,
                              msg="Negative test probability should be ~9.16%")
        
        print("\n✓ Test 3 PASSED: Moderate prevalence and test performance")
        print(f"  Positive test: {pos_prob:.2f}% (expected ~69.57%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected ~9.16%)")
    
    def test_normal_case_4_covid_pcr_example(self):
        """
        Test Case 4: Real-world COVID-19 PCR test scenario
        
        Scenario: 5% prevalence, 98% sensitivity, 98% specificity
        Expected: Positive test ~72.1%, Negative test ~0.11%
        """
        calculator = DiagnosticCalculator(
            prevalence=5.0,
            sensitivity=98.0,
            specificity=98.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # Expected calculations:
        # P(Test+) = (0.98 × 0.05) + (0.02 × 0.95) = 0.068
        # P(Disease|Test+) = (0.98 × 0.05) / 0.068 = 0.7206 = 72.06%
        # P(Disease|Test-) = (0.02 × 0.05) / 0.932 = 0.0011 = 0.11%
        
        self.assertAlmostEqual(pos_prob, 72.06, places=1,
                              msg="Positive test probability should be ~72.06%")
        self.assertAlmostEqual(neg_prob, 0.11, places=2,
                              msg="Negative test probability should be ~0.11%")
        
        print("\n✓ Test 4 PASSED: COVID-19 PCR test scenario")
        print(f"  Positive test: {pos_prob:.2f}% (expected ~72.06%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected ~0.11%)")
    
    # ========================================================================
    # EDGE TEST CASES - Boundary Conditions
    # ========================================================================
    
    def test_edge_case_1_zero_prevalence(self):
        """
        Edge Case 1: Zero prevalence (disease doesn't exist in population)
        
        Scenario: 0% prevalence, regardless of test performance
        Expected: Both positive and negative tests should show 0% disease probability
        """
        calculator = DiagnosticCalculator(
            prevalence=0.0,
            sensitivity=95.0,
            specificity=90.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        self.assertAlmostEqual(pos_prob, 0.0, places=10,
                              msg="Zero prevalence should yield 0% probability for positive test")
        self.assertAlmostEqual(neg_prob, 0.0, places=10,
                              msg="Zero prevalence should yield 0% probability for negative test")
        
        print("\n✓ Edge Test 1 PASSED: Zero prevalence")
        print(f"  Positive test: {pos_prob:.10f}% (expected 0%)")
        print(f"  Negative test: {neg_prob:.10f}% (expected 0%)")
    
    def test_edge_case_2_perfect_test(self):
        """
        Edge Case 2: Perfect test (100% sensitivity and 100% specificity)
        
        Scenario: 20% prevalence with perfect test
        Expected: Positive test 100%, Negative test 0%
        """
        calculator = DiagnosticCalculator(
            prevalence=20.0,
            sensitivity=100.0,
            specificity=100.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        self.assertAlmostEqual(pos_prob, 100.0, places=10,
                              msg="Perfect test should yield 100% probability for positive test")
        self.assertAlmostEqual(neg_prob, 0.0, places=10,
                              msg="Perfect test should yield 0% probability for negative test")
        
        print("\n✓ Edge Test 2 PASSED: Perfect test (100% sens/spec)")
        print(f"  Positive test: {pos_prob:.2f}% (expected 100%)")
        print(f"  Negative test: {neg_prob:.10f}% (expected 0%)")
    
    def test_edge_case_3_useless_test(self):
        """
        Edge Case 3: Completely useless test (0% sensitivity and 0% specificity)
        
        Scenario: 30% prevalence, test always gives wrong result
        Expected: Positive test 0%, Negative test should equal prevalence
        """
        calculator = DiagnosticCalculator(
            prevalence=30.0,
            sensitivity=0.0,
            specificity=0.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # With 0% sensitivity and 0% specificity:
        # Test+ only when no disease, Test- only when disease
        # P(Disease|Test+) = 0 (never positive when disease present)
        # P(Disease|Test-) = 100% (only negative when disease present)
        
        self.assertAlmostEqual(pos_prob, 0.0, places=10,
                              msg="0% sensitivity means positive test never indicates disease")
        self.assertAlmostEqual(neg_prob, 100.0, places=10,
                              msg="0% specificity means negative test always indicates disease")
        
        print("\n✓ Edge Test 3 PASSED: Useless test (0% sens/spec)")
        print(f"  Positive test: {pos_prob:.10f}% (expected 0%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected 100%)")
    
    def test_edge_case_4_maximum_prevalence(self):
        """
        Edge Case 4: Maximum prevalence (100% - everyone has disease)
        
        Scenario: 100% prevalence with typical test performance
        Expected: Positive test 100%, Negative test 100%
        """
        calculator = DiagnosticCalculator(
            prevalence=100.0,
            sensitivity=95.0,
            specificity=90.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        self.assertAlmostEqual(pos_prob, 100.0, places=10,
                              msg="100% prevalence should yield 100% for positive test")
        self.assertAlmostEqual(neg_prob, 100.0, places=10,
                              msg="100% prevalence should yield 100% for negative test")
        
        print("\n✓ Edge Test 4 PASSED: Maximum prevalence (100%)")
        print(f"  Positive test: {pos_prob:.2f}% (expected 100%)")
        print(f"  Negative test: {neg_prob:.2f}% (expected 100%)")
    
    def test_edge_case_5_extremely_rare_disease(self):
        """
        Edge Case 5: Extremely rare disease (0.01% prevalence)
        
        Scenario: Very rare disease with excellent test (99% sens/spec)
        Expected: Low positive predictive value despite excellent test
        """
        calculator = DiagnosticCalculator(
            prevalence=0.01,
            sensitivity=99.0,
            specificity=99.0
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # With such rare disease, most positives are false positives
        # P(Test+) = (0.99 × 0.0001) + (0.01 × 0.9999) = 0.010098
        # P(Disease|Test+) = (0.99 × 0.0001) / 0.010098 ≈ 0.98%
        
        self.assertLess(pos_prob, 1.0,
                       msg="Extremely rare disease should have low PPV even with excellent test")
        self.assertLess(neg_prob, 0.001,
                       msg="Negative test should nearly rule out extremely rare disease")
        
        print("\n✓ Edge Test 5 PASSED: Extremely rare disease (0.01%)")
        print(f"  Positive test: {pos_prob:.4f}% (should be <1%)")
        print(f"  Negative test: {neg_prob:.6f}% (should be very low)")
    
    def test_edge_case_6_decimal_precision(self):
        """
        Edge Case 6: Decimal precision with non-round numbers
        
        Scenario: Test with decimal values to ensure precision handling
        Expected: Accurate calculations maintained with decimal inputs
        """
        calculator = DiagnosticCalculator(
            prevalence=7.35,
            sensitivity=87.62,
            specificity=91.48
        )
        
        pos_prob = calculator.get_probability_positive_test()
        neg_prob = calculator.get_probability_negative_test()
        
        # Verify probabilities are in valid range
        self.assertGreaterEqual(pos_prob, 0.0,
                               msg="Probability cannot be negative")
        self.assertLessEqual(pos_prob, 100.0,
                            msg="Probability cannot exceed 100%")
        self.assertGreaterEqual(neg_prob, 0.0,
                               msg="Probability cannot be negative")
        self.assertLessEqual(neg_prob, 100.0,
                            msg="Probability cannot exceed 100%")
        
        # Verify reasonable relationship (neg should be lower than pos for low prevalence)
        self.assertLess(neg_prob, pos_prob,
                       msg="For low prevalence, negative test prob should be < positive test prob")
        
        print("\n✓ Edge Test 6 PASSED: Decimal precision handling")
        print(f"  Positive test: {pos_prob:.4f}%")
        print(f"  Negative test: {neg_prob:.4f}%")
    
    # ========================================================================
    # INPUT VALIDATION TESTS
    # ========================================================================
    
    def test_invalid_prevalence_negative(self):
        """Test that negative prevalence raises ValueError"""
        with self.assertRaises(ValueError) as context:
            DiagnosticCalculator(prevalence=-5.0, sensitivity=95.0, specificity=90.0)
        
        self.assertIn("Prevalence must be between 0 and 100", str(context.exception))
        print("\n✓ Validation Test PASSED: Negative prevalence rejected")
    
    def test_invalid_prevalence_over_100(self):
        """Test that prevalence > 100 raises ValueError"""
        with self.assertRaises(ValueError) as context:
            DiagnosticCalculator(prevalence=150.0, sensitivity=95.0, specificity=90.0)
        
        self.assertIn("Prevalence must be between 0 and 100", str(context.exception))
        print("\n✓ Validation Test PASSED: Prevalence > 100% rejected")
    
    def test_invalid_sensitivity_negative(self):
        """Test that negative sensitivity raises ValueError"""
        with self.assertRaises(ValueError) as context:
            DiagnosticCalculator(prevalence=10.0, sensitivity=-10.0, specificity=90.0)
        
        self.assertIn("Sensitivity must be between 0 and 100", str(context.exception))
        print("\n✓ Validation Test PASSED: Negative sensitivity rejected")
    
    def test_invalid_specificity_over_100(self):
        """Test that specificity > 100 raises ValueError"""
        with self.assertRaises(ValueError) as context:
            DiagnosticCalculator(prevalence=10.0, sensitivity=95.0, specificity=105.0)
        
        self.assertIn("Specificity must be between 0 and 100", str(context.exception))
        print("\n✓ Validation Test PASSED: Specificity > 100% rejected")
    
    def test_invalid_type_string(self):
        """Test that string inputs raise TypeError"""
        with self.assertRaises(TypeError) as context:
            DiagnosticCalculator(prevalence="10", sensitivity=95.0, specificity=90.0)
        
        self.assertIn("must be a number", str(context.exception))
        print("\n✓ Validation Test PASSED: String input rejected")
    
    def test_invalid_type_none(self):
        """Test that None inputs raise TypeError"""
        with self.assertRaises(TypeError) as context:
            DiagnosticCalculator(prevalence=10.0, sensitivity=None, specificity=90.0)
        
        self.assertIn("must be a number", str(context.exception))
        print("\n✓ Validation Test PASSED: None input rejected")
    
    # ========================================================================
    # FUNCTIONALITY TESTS
    # ========================================================================
    
    def test_get_detailed_results(self):
        """Test that get_detailed_results returns complete dictionary"""
        calculator = DiagnosticCalculator(
            prevalence=10.0,
            sensitivity=95.0,
            specificity=90.0
        )
        
        results = calculator.get_detailed_results()
        
        # Verify all required keys exist
        self.assertIn('inputs', results)
        self.assertIn('probabilities', results)
        self.assertIn('interpretations', results)
        self.assertIn('calculations', results)
        
        # Verify nested structure
        self.assertIn('positive_test', results['probabilities'])
        self.assertIn('negative_test', results['probabilities'])
        self.assertIn('positive', results['interpretations'])
        self.assertIn('negative', results['interpretations'])
        
        print("\n✓ Functionality Test PASSED: get_detailed_results returns complete data")


def run_test_suite():
    """Run the complete test suite with detailed output"""
    print("\n" + "="*70)
    print("DIAGNOSTIC CALCULATOR - COMPREHENSIVE TEST SUITE")
    print("="*70)
    print("\nRunning tests...\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestDiagnosticCalculator)
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n ALL TESTS PASSED!")
    else:
        print("\n SOME TESTS FAILED")
    
    print("="*70 + "\n")
    
    return result


if __name__ == "__main__":
    run_test_suite()