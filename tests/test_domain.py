from datetime import date

from claimlens.domain import Vehicle, Policy


def test_policy_covers_only_dates_inside_its_period():
    car = Vehicle(registration="MH12AB1234", make="Maruti", year=2022)
    policy = Policy(
        number="P-1", vehicle=car, start=date(2026, 1, 1), end=date(2026, 12, 1)
    )

    assert policy.covers(date(2026, 6, 15))
    assert not policy.covers(date(2027, 1, 1))
    assert policy.vehicle.make == "Maruti"
