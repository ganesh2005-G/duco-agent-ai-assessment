from agents.auth_agent import AuthAgent
from agents.cob_agent import COBAgent


def test_cob_breakdown_balances_to_total_cost():
    result = COBAgent().calculate()

    assert result["primary_paid"] + result["secondary_paid"] + result["out_of_pocket"] == result["total_cost"]
    assert result["out_of_pocket"] == 45_000


def test_pre_authorization_letter_contains_sample_procedure():
    letter = AuthAgent().generate()

    assert "CPT 29888" in letter
    assert "CPT 29881" in letter
    assert "₹4,50,000" in letter
