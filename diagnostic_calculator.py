"""
Diagnostic Test Probability Calculator
Using Bayes' Theorem for Medical Diagnostics

This application calculates the probability of disease given test results
based on prevalence, sensitivity, and specificity.
"""

class DiagnosticCalculator:
    """
    A calculator that uses Bayes' Theorem to compute disease probabilities
    based on diagnostic test results.
    """
    
    def __init__(self, prevalence, sensitivity, specificity):
        """
        Initialize the diagnostic calculator with test parameters.
        
        Args:
            prevalence (float): Prior probability of disease (0-100%)
            sensitivity (float): P(Test+|Disease+) - True positive rate (0-100%)
            specificity (float): P(Test-|Disease-) - True negative rate (0-100%)
        
        Raises:
            ValueError: If any parameter is outside valid range [0, 100]
        """
        self.validate_inputs(prevalence, sensitivity, specificity)
        
        # Store as percentages
        self.prevalence = prevalence
        self.sensitivity = sensitivity
        self.specificity = specificity
        
        # Convert to probabilities (0-1 range)
        self.p_disease = prevalence / 100
        self.p_no_disease = 1 - self.p_disease
        self.p_test_pos_given_disease = sensitivity / 100
        self.p_test_neg_given_no_disease = specificity / 100
        
        # Calculate derived probabilities
        self.p_test_pos_given_no_disease = 1 - self.p_test_neg_given_no_disease
        self.p_test_neg_given_disease = 1 - self.p_test_pos_given_disease
        
        # Calculate marginal probabilities
        self.p_test_pos = self._calculate_marginal_positive()
        self.p_test_neg = self._calculate_marginal_negative()
        
        # Calculate posterior probabilities using Bayes' Theorem
        self.p_disease_given_pos = self._calculate_posterior_positive()
        self.p_disease_given_neg = self._calculate_posterior_negative()
    
    @staticmethod
    def validate_inputs(prevalence, sensitivity, specificity):
        """
        Validate that all input parameters are within valid range.
        
        Args:
            prevalence (float): Disease prevalence percentage
            sensitivity (float): Test sensitivity percentage
            specificity (float): Test specificity percentage
        
        Raises:
            ValueError: If any parameter is invalid
            TypeError: If any parameter is not a number
        """
        # Check types
        for value, name in [(prevalence, 'Prevalence'), 
                           (sensitivity, 'Sensitivity'), 
                           (specificity, 'Specificity')]:
            if not isinstance(value, (int, float)):
                raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        
        # Check ranges
        if not 0 <= prevalence <= 100:
            raise ValueError(f"Prevalence must be between 0 and 100, got {prevalence}")
        
        if not 0 <= sensitivity <= 100:
            raise ValueError(f"Sensitivity must be between 0 and 100, got {sensitivity}")
        
        if not 0 <= specificity <= 100:
            raise ValueError(f"Specificity must be between 0 and 100, got {specificity}")
    
    def _calculate_marginal_positive(self):
        """
        Calculate P(Test+) - the marginal probability of a positive test.
        
        Returns:
            float: Probability of positive test result
        """
        return (self.p_test_pos_given_disease * self.p_disease + 
                self.p_test_pos_given_no_disease * self.p_no_disease)
    
    def _calculate_marginal_negative(self):
        """
        Calculate P(Test-) - the marginal probability of a negative test.
        
        Returns:
            float: Probability of negative test result
        """
        return (self.p_test_neg_given_disease * self.p_disease + 
                self.p_test_neg_given_no_disease * self.p_no_disease)
    
    def _calculate_posterior_positive(self):
        """
        Calculate P(Disease|Test+) using Bayes' Theorem.
        
        Returns:
            float: Probability of disease given positive test
        """
        if self.p_test_pos == 0:
            return 0
        return (self.p_test_pos_given_disease * self.p_disease) / self.p_test_pos
    
    def _calculate_posterior_negative(self):
        """
        Calculate P(Disease|Test-) using Bayes' Theorem.
        
        Returns:
            float: Probability of disease given negative test
        """
        if self.p_test_neg == 0:
            return 0
        return (self.p_test_neg_given_disease * self.p_disease) / self.p_test_neg
    
    def get_probability_positive_test(self):
        """
        Get the probability of disease given a positive test result.
        
        Returns:
            float: Percentage probability (0-100)
        """
        return self.p_disease_given_pos * 100
    
    def get_probability_negative_test(self):
        """
        Get the probability of disease given a negative test result.
        
        Returns:
            float: Percentage probability (0-100)
        """
        return self.p_disease_given_neg * 100
    
    def get_detailed_results(self):
        """
        Get comprehensive results including all probabilities and interpretations.
        
        Returns:
            dict: Dictionary containing all calculated values and interpretations
        """
        pos_prob = self.get_probability_positive_test()
        neg_prob = self.get_probability_negative_test()
        
        return {
            'inputs': {
                'prevalence': self.prevalence,
                'sensitivity': self.sensitivity,
                'specificity': self.specificity
            },
            'probabilities': {
                'positive_test': pos_prob,
                'negative_test': neg_prob
            },
            'interpretations': {
                'positive': self._interpret_positive(pos_prob),
                'negative': self._interpret_negative(neg_prob)
            },
            'calculations': {
                'p_test_positive': self.p_test_pos,
                'p_test_negative': self.p_test_neg,
                'p_disease': self.p_disease,
                'p_no_disease': self.p_no_disease
            }
        }
    
    def _interpret_positive(self, probability):
        """
        Provide clinical interpretation for positive test result.
        
        Args:
            probability (float): Probability percentage
        
        Returns:
            str: Clinical interpretation
        """
        if probability > 80:
            return "High probability - strong evidence for disease presence"
        elif probability > 50:
            return "Moderate-high probability - disease is likely"
        elif probability > 20:
            return "Low-moderate probability - further testing recommended"
        else:
            return "Low probability - positive result may be false positive"
    
    def _interpret_negative(self, probability):
        """
        Provide clinical interpretation for negative test result.
        
        Args:
            probability (float): Probability percentage
        
        Returns:
            str: Clinical interpretation
        """
        if probability > 20:
            return "Significant probability despite negative test - caution advised"
        elif probability > 5:
            return "Low probability but not negligible - consider clinical context"
        elif probability > 1:
            return "Very low probability - negative test is reassuring"
        else:
            return "Extremely low probability - negative test strongly suggests no disease"
    
    def display_results(self):
        """
        Display formatted results to console with calculations and interpretations.
        """
        print("\n" + "="*70)
        print("DIAGNOSTIC TEST PROBABILITY CALCULATOR - RESULTS")
        print("="*70)
        
        print("\nINPUT PARAMETERS:")
        print(f"  Prevalence (Prior):  {self.prevalence:.2f}%")
        print(f"  Sensitivity:         {self.sensitivity:.2f}%")
        print(f"  Specificity:         {self.specificity:.2f}%")
        
        print("\n" + "-"*70)
        print("BAYES' THEOREM CALCULATIONS:")
        print("-"*70)
        
        pos_prob = self.get_probability_positive_test()
        neg_prob = self.get_probability_negative_test()
        
        print("\nP(Disease|Test+) = [P(Test+|Disease) × P(Disease)] / P(Test+)")
        print(f"                 = [{self.p_test_pos_given_disease:.4f} × {self.p_disease:.4f}] / {self.p_test_pos:.4f}")
        print(f"                 = {self.p_disease_given_pos:.4f}")
        print(f"                 = {pos_prob:.2f}%")
        
        print("\nP(Disease|Test-) = [P(Test-|Disease) × P(Disease)] / P(Test-)")
        print(f"                 = [{self.p_test_neg_given_disease:.4f} × {self.p_disease:.4f}] / {self.p_test_neg:.4f}")
        print(f"                 = {self.p_disease_given_neg:.4f}")
        print(f"                 = {neg_prob:.2f}%")
        
        print("\n" + "="*70)
        print("CLINICAL INTERPRETATION:")
        print("="*70)
        
        print(f"\n✓ POSITIVE TEST RESULT:")
        print(f"  Probability of Disease: {pos_prob:.2f}%")
        print(f"  Interpretation: {self._interpret_positive(pos_prob)}")
        
        print(f"\n✓ NEGATIVE TEST RESULT:")
        print(f"  Probability of Disease: {neg_prob:.2f}%")
        print(f"  Interpretation: {self._interpret_negative(neg_prob)}")
        
        print("\n" + "="*70 + "\n")


def main():
    """
    Main function to run the diagnostic calculator interactively.
    """
    print("="*70)
    print("DIAGNOSTIC TEST PROBABILITY CALCULATOR")
    print("Using Bayes' Theorem for Medical Diagnostics")
    print("="*70)

    while True:
        try:
            # Get user inputs
            print("\nPlease enter the following parameters (as percentages):")
            print("(Type 'quit' or 'exit' to stop the program)\n")

            prevalence_input = input("Prevalence of disease (0-100%): ").strip()
            if prevalence_input.lower() in ('quit', 'exit', 'q'):
                print("\nThank you for using the Diagnostic Calculator. Goodbye!")
                break
            prevalence = float(prevalence_input)

            sensitivity_input = input("Sensitivity - P(Test+|Disease+) (0-100%): ").strip()
            if sensitivity_input.lower() in ('quit', 'exit', 'q'):
                print("\nThank you for using the Diagnostic Calculator. Goodbye!")
                break
            sensitivity = float(sensitivity_input)

            specificity_input = input("Specificity - P(Test-|Disease-) (0-100%): ").strip()
            if specificity_input.lower() in ('quit', 'exit', 'q'):
                print("\nThank you for using the Diagnostic Calculator. Goodbye!")
                break
            specificity = float(specificity_input)

            # Create calculator and display results
            calculator = DiagnosticCalculator(prevalence, sensitivity, specificity)
            calculator.display_results()

            # Ask if user wants to continue
            continue_input = input("Calculate another? (yes/no): ").strip().lower()
            if continue_input in ('no', 'n', 'quit', 'exit', 'q'):
                print("\nThank you for using the Diagnostic Calculator. Goodbye!")
                break

        except ValueError as e:
            print(f"\nError: {e}")
            print("Please ensure all inputs are valid numbers between 0 and 100.")
        except TypeError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nCalculation cancelled by user. Goodbye!")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()