from datetime import date

import pytest

from claimlens.domain import (
    AccidentClaim,
    DamagePhoto,
    FloodClaim,
    Policy,
    TheftClaim,
    Vehicle,
)


def test_policy_covers_only_dates_inside_its_period():
    car = Vehicle(registration="MH12AB1234", make="Maruti", year=2022)
    policy = Policy(
        number="P-1", vehicle=car, start=date(2026, 1, 1), end=date(2026, 12, 31)
    )

    assert policy.covers(date(2026, 6, 15))
    assert not policy.covers(date(2027, 1, 1))
    assert policy.vehicle.make == "Maruti"


def make_claim(day, claim_type=AccidentClaim):
    car = Vehicle(registration="MH12AB1234", make="Maruti", year=2022)
    policy = Policy(
        number="P-1", vehicle=car, start=date(2026, 1, 1), end=date(2026, 12, 31)
    )
    return claim_type(number="C-1", policy=policy, incident_date=day)


def test_claim_rejects_duplicate_photo():
    claim = make_claim(date(2026, 6, 15))
    claim.add_photo(DamagePhoto(filename="a.jpg", checksum="abc"))

    with pytest.raises(ValueError):
        claim.add_photo(DamagePhoto(filename="b.jpg", checksum="abc"))

    assert len(claim.photos) == 1


def test_claim_outside_policy_period_is_not_covered():

    claim = make_claim(date(2027, 1, 1))
    assert not claim.is_covered()


def test_each_claim_type_reports_its_missing_documents():
    day = date(2026, 6, 15)
    accident = make_claim(day)
    theft = make_claim(day, TheftClaim)

    assert accident.missing_documents({"photos"}) == ["repair_estimate"]
    assert theft.missing_documents({"photos"}) == ["fir", "rc_book"]


def test_flood_claim_needs_photos_and_weather_report():
    flood = make_claim(date(2026, 6, 15), FloodClaim)

    assert flood.missing_documents(set()) == ["photos", "weather_report"]
