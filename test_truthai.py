from mistralai import agents

from main import agent

REPLY = (
    "Specialty: History\n\nVerdict:\nPartially Correct\n\nSummary:\n"
    "Barbarian invasions contributed significantly to the fall of the Western Roman Empire.\n\n"
    "Evidence:\n- Repeated invasions weakened Roman security.\n\n"
    "Missing Information:\n- Economic decline\n\nConfidence:\nHigh"
)


async def test_offline_run() -> None:
    model = agents.testing.ScriptedModel([agents.testing.reply(REPLY)])
    state = await agent.override(model=model).run(
        "The Roman Empire fell because of barbarian invasions."
    )
    assert isinstance(state, agents.Completed), state
    assert state.text == REPLY
    assert not state.tool_calls
    model.assert_consumed()
