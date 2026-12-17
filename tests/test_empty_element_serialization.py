"""Regression tests for #115: empty complex elements are serialized as ``{}``.

Older releases serialized an empty complex element inside a list as ``null``,
for example ``CareTeamParticipant(role=[{}]).json()`` gave
``'{"role":[null]}'``. ``null`` is not allowed inside a FHIR JSON array, so the
output could not be loaded again.
"""

import importlib
import json

import pytest

__author__ = "onepunchmed"

PACKAGES = ("fhir.resources", "fhir.resources.R4B", "fhir.resources.STU3")


def test_issue_115_example():
    """The example from the issue (``CareTeamParticipant.role`` is a list in R4B)."""
    from fhir.resources.R4B.careteam import CareTeamParticipant

    participant = CareTeamParticipant(role=[{}])

    assert participant.model_dump_json() == '{"role":[{}]}'
    assert participant.model_dump() == {"role": [{}]}


@pytest.mark.parametrize("package", PACKAGES)
def test_empty_complex_elements_are_not_null(package):
    Patient = importlib.import_module(package + ".patient").Patient

    patient = Patient(
        name=[{}, {"family": "Example"}],
        maritalStatus={},
        contact=[{}],
    )
    expected = {
        "resourceType": "Patient",
        "name": [{}, {"family": "Example"}],
        "maritalStatus": {},
        "contact": [{}],
    }

    assert json.loads(patient.model_dump_json()) == expected
    assert patient.model_dump() == expected
    assert patient.model_dump(exclude_none=True) == expected
