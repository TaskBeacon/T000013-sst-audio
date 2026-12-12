from collections import Counter

import pytest

from src.utils import Controller, generate_sst_conditions, score_response


def test_block_counts_and_stop_run():
    for seed in (73105, 10839, 84652):
        labels = generate_sst_conditions(70, seed=seed)
        assert Counter(labels) == dict(go_left=26, go_right=26, stop_left=9, stop_right=9)
        assert all(label.startswith("go") for label in labels[:3])
        assert "sssss" not in "".join(label[0] for label in labels)
    with pytest.raises(ValueError):
        generate_sst_conditions(3, stop_ratio=1)


def test_staircase_follows_latest_outcome_not_cumulative_fraction():
    controller = Controller(enable_logging=False)
    for success, ssd in [(True, .30), (True, .35), (False, .30), (False, .25), (True, .30)]:
        controller.update(success, "left")
        assert controller.get_ssd("right") == ssd
    for outcome, bound in ((False, .05), (True, .50)):
        for _ in range(20):
            controller.update(outcome)
        assert controller.get_ssd() == bound


def test_late_and_early_failure_use_first_response():
    assert score_response("f", None, None)["outcome"] == "go_miss"
    assert not score_response("f", "j", .3)["correct"]
    assert score_response("f", None, None, .25)["correct"]
    late = score_response("f", None, None, .25, "j", .13)
    assert late["response_rt"] == pytest.approx(.38)
    assert late["outcome"] == "failed_on_stop"
    early = score_response("f", "f", .15, .25, "j", .1)
    assert early == dict(response_key="f", response_rt=.15, correct=False, outcome="failed_pre_stop")


def test_sampler_uses_framework_rng_and_transfers_late_responses():
    from random import Random
    from psyflow.sim.contracts import Observation, SessionInfo
    from responders.task_sampler import TaskSamplerResponder

    model = TaskSamplerResponder(p_hit_go=1, p_fail_stop=1, rt_go_mean_s=.32, rt_go_sd_s=0)
    model.start_session(SessionInfo("sim", "test", 123, "sim"), Random(123))

    def act(label, stage, condition, deadline):
        return model.act(Observation(
            1, label, ["f", "j"], deadline, condition_id=condition, task_factors={"stage": stage}
        ))

    assert act("go", "go_response_window", "go_left", 1).key == "f"
    assert act("go_ssd", "pre_stop_go_window", "stop_right", .25).key is None
    late = act("stop", "stop_signal_window", "stop_right", .75)
    assert late.key == "j"
    assert late.rt_s == pytest.approx(.07, abs=.0001)
