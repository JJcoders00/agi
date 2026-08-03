from jagi.workspace.pcw.scorers import (
    GoalRelevanceScorer,
    SurpriseScorer,
    InformationValueScorer,
    CausalImportanceScorer,
)

def test_goal_relevance_scorer():
    scorer = GoalRelevanceScorer()
    
    # Exact Match
    context = {"goal": "find the golden key"}
    item = "find the golden key"
    res = scorer.score(item, [], context)
    assert res.value == 1.0
    
    # Partial Match
    item2 = "you see the golden key"
    res2 = scorer.score(item2, [], context)
    # goal: find, the, golden, key (4 words)
    # overlap: the, golden, key (3 words)
    assert res2.value == 0.75
    
    # No Overlap
    item3 = "go north"
    res3 = scorer.score(item3, [], context)
    assert res3.value == 0.0

def test_surprise_scorer():
    scorer = SurpriseScorer()
    
    res1 = scorer.score("You are in a vault.", [], {})
    assert res1.value == 1.0
    
    res2 = scorer.score("You unlocked the door.", [], {})
    assert res2.value == 0.1

def test_information_value_scorer():
    scorer = InformationValueScorer()
    
    res1 = scorer.score("locked door requires golden key", [], {})
    assert res1.value == 1.0
    
    res2 = scorer.score("You see a rusty key.", [], {})
    assert res2.value == 1.0
    
    res3 = scorer.score("Exits lead to: 1, 2", [], {})
    assert res3.value == 0.0

def test_causal_importance_scorer():
    scorer = CausalImportanceScorer()
    
    res1 = scorer.score("You unlocked the door.", [], {})
    assert res1.value == 0.8
    
    res2 = scorer.score("You are in a room.", [], {})
    assert res2.value == 0.2
