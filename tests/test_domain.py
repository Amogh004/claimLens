from datetime import date

import pytest

from claimlens.domain import Claim, DamagePhoto, Policy, Vehicle


def test_policy_covers_only_dates_inside_its_period():
    car = Vehicle(registration="MH12AB1234", make="Maruti", year=2022)
    policy = Policy(
        number="P-1", vehicle=car, start=date(2026, 1, 1), end=date(2026, 12, 1)
    )

    assert policy.covers(date(2026, 6, 15))
    assert not policy.covers(date(2027, 1, 1))
    assert policy.vehicle.make == "Maruti"


def make_claim(day):
    car = Vehicle(registration="MH12AB1234", make="Maruti", year=2022)
    policy = Policy(
        number="P-1", vehicle=car, start=date(2026, 1, 1), end=date(2026, 12, 1)
    )
    return Claim(number="C-1", policy=policy, incident_date=day)


def test_claim_rejects_duplicate_photo():
    claim = make_claim(date(2026, 6, 15))
    claim.add_photo(DamagePhoto(filename="a.jpg", checksum="abc"))

    with pytest.raises(ValueError):
        claim.add_photo(DamagePhoto(filename="b.jpg", checksum="abc"))

    assert len(claim.photos) == 1


def test_claim_outside_policy_period_is_not_covered():

    claim = make_claim(date(2027, 1, 1))
    assert not claim.is_covered()
