from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from services.nlp_service import NLPService
from services.risk_service import RiskService


def test_intent_classifier_detects_fraud():
    service = NLPService()
    intent, confidence = service.classify_intent("I did not make this unauthorized card transaction")
    assert intent == "fraud"
    assert 0 <= confidence <= 1


def test_risk_assessment_escalates_denied_transaction():
    service = RiskService()
    result = service.assess(amount=10000, location="Unknown City", time="02:14",
                            account_age_days=20, transactions_last_hour=5,
                            device_known=False, customer_denies=True)
    assert result["risk_level"] == "High"
    assert result["risk_score"] >= 0.65


def test_risk_assessment_returns_valid_level():
    service = RiskService()
    result = service.assess(amount=250, location="Chennai", time="12:30",
                            account_age_days=1000, transactions_last_hour=1,
                            device_known=True, customer_denies=False)
    assert result["risk_level"] in {"Low", "Medium", "High"}
