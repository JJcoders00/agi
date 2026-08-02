from jagi.agent.dummy import DummyAgent
from jagi.learning.dummy import DummyLearningAlgorithm
from jagi.memory.dummy import DummyMemory
from jagi.planner.dummy import DummyPlanner
from jagi.reasoning.dummy import DummyReasoningEngine
from jagi.world_model.dummy import DummyWorldModel


def test_dummy_agent_instantiation():
    memory = DummyMemory()
    planner = DummyPlanner()
    reasoning = DummyReasoningEngine()
    learning = DummyLearningAlgorithm()
    world_model = DummyWorldModel()

    agent = DummyAgent(
        memory=memory,
        planner=planner,
        reasoning=reasoning,
        learning=learning,
        world_model=world_model
    )

    result = agent.run_episode("env")
    assert result == ["step_1_for_dummy_goal", "step_2_for_dummy_goal"]

    # Check memory
    assert memory.read("last_plan") == [["step_1_for_dummy_goal", "step_2_for_dummy_goal"]]
