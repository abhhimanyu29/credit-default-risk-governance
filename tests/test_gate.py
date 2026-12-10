from crgov.validate import evaluate_gate
G = {"min_auc": .75, "min_ks": .40, "max_calibration_excess_gap": .02, "max_portfolio_pd_error": .02, "max_generalisation_gap": .05, "min_uplift_vs_champion": .002}
GOOD = {"auc": .80, "ks": .50, "calibration_excess_gap": 0., "portfolio_pd_error": .005}
def test_bootstrap_pass():
    r=evaluate_gate(GOOD,None,.82,G); assert r["passed"] and r["bootstrap"]
def test_each_failure_blocks():
    assert not evaluate_gate({**GOOD,"auc":.70},None,.72,G)["passed"]
    assert not evaluate_gate({**GOOD,"ks":.3},None,.82,G)["passed"]
    assert not evaluate_gate({**GOOD,"calibration_excess_gap":.08},None,.82,G)["passed"]
    assert not evaluate_gate({**GOOD,"portfolio_pd_error":.06},None,.82,G)["passed"]
    assert not evaluate_gate(GOOD,None,.95,G)["passed"]
def test_must_beat_champion():
    assert not evaluate_gate(GOOD,dict(GOOD),.82,G)["passed"]
    assert evaluate_gate({**GOOD,"auc":.81},dict(GOOD),.82,G)["passed"]
