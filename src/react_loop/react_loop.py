def react_loop(orchestrator, timeline, max_steps=3):
    state = None
    for _ in range(max_steps):
        state = orchestrator.reason(timeline)
    return state
