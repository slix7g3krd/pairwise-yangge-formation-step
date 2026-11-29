import pytest
import game.yangge as mod

CASES = [
    ("ygg_formation_substep", (1,)),
    ("ygg_anim_barrier", (1,)),
    ("ygg_crowd_priority", (1,)),
    ("ygg_beat_clock", (1,)),
    ("ygg_pool_generation", (1,)),
    ("ygg_blend_phase", (1,)),
    ("load_yangge", (1,)),
    ("build_yangge", (1,)),
    ("step_yangge", (1,)),
    ("validate_yangge", (1,)),
    ("metrics_yangge", (1,)),
    ("audit_yangge", (1,)),
    ("fallback_yangge", (1,)),
    ("determinism_yangge", (1,)),
    ("replay_yangge", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
