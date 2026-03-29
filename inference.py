from models import Rule, RuleCondition, Disease, Symptom

class InferenceEngine:
    """
    Expert System Inference Engine using Forward Chaining.
    Matches symptoms to rules to diagnose potential diseases.
    """
    
    def __init__(self, symptoms_ids):
        """
        :param symptoms_ids: List of symptom IDs provided by the user.
        """
        # Ensure all IDs are integers for correct comparison with DB IDs
        self.user_symptoms = {int(sid) for sid in symptoms_ids}
        self.results = []

    def run(self):
        """
        Executes the forward chaining logic.
        """
        # Fetch all rules from the database
        all_rules = Rule.query.all()
        
        disease_scores = {} # disease_id -> max_confidence_score

        for rule in all_rules:
            # Get all symptom IDs required for this rule
            rule_symptom_ids = {condition.symptom_id for condition in rule.conditions}
            
            if not rule_symptom_ids:
                continue
            
            # Find matching symptoms
            matching_symptoms = self.user_symptoms.intersection(rule_symptom_ids)
            
            if len(matching_symptoms) > 0:
                # Calculate match percentage
                match_ratio = len(matching_symptoms) / len(rule_symptom_ids)
                
                # Calculate confidence score (normalized to 0-100)
                confidence = match_ratio * rule.confidence_weight * 100
                
                # Get the disease associated with this rule
                disease = rule.disease
                
                # Keep the highest confidence score for each disease
                if disease.id not in disease_scores or confidence > disease_scores[disease.id]['score']:
                    disease_scores[disease.id] = {
                        'disease': disease,
                        'score': round(confidence, 2),
                        'matched_symptoms': matching_symptoms,
                        'total_rule_symptoms': rule_symptom_ids,
                        'explanation': f"Matches {len(matching_symptoms)} out of {len(rule_symptom_ids)} symptoms for this condition."
                    }

        # Convert the scores into a sorted list of results
        sorted_results = sorted(
            disease_scores.values(), 
            key=lambda x: x['score'], 
            reverse=True
        )
        
        return sorted_results
