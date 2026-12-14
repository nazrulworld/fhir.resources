"""Regression tests for #202: STU3, R4B and R5 models used in one process.

Before fhir-core kept a separate type map per FHIR release, the release that
was imported last decided which classes nested resources were loaded into.
For example, loading an R5 ``Bundle`` after STU3 had been imported put the
entry resources into STU3 classes and rejected valid R5 fields.

Each import order runs in a fresh interpreter, because the failure depended on
which release was imported first.
"""

import itertools
import subprocess
import sys
import textwrap

import pytest

__author__ = "onepunchmed"

RELEASES = ("STU3", "R4B", "R5")

CHECK_SCRIPT = textwrap.dedent(
    """
    import importlib
    import sys

    import pydantic

    PACKAGES = {
        "STU3": "fhir.resources.STU3",
        "R4B": "fhir.resources.R4B",
        "R5": "fhir.resources",
    }

    def load(release, module_name, class_name):
        module = importlib.import_module(PACKAGES[release] + "." + module_name)
        return getattr(module, class_name)

    def assert_release(obj, release):
        expected = PACKAGES[release] + "."
        module = type(obj).__module__
        assert module.startswith(expected), (release, module)
        if release == "R5":
            assert ".STU3." not in module and ".R4B." not in module, module

    # Organization.address exists in STU3 and R4B but was removed in R5.
    ORGANIZATION = {
        "resourceType": "Organization",
        "id": "org-1",
        "name": "Example Organization",
        "address": [{"city": "Example City"}],
    }

    def check(release):
        Bundle = load(release, "bundle", "Bundle")
        Parameters = load(release, "parameters", "Parameters")
        Patient = load(release, "patient", "Patient")

        patient_entry = {"resource": {"resourceType": "Patient", "id": "p-1"}}
        bundle = Bundle.model_validate(
            {"resourceType": "Bundle", "type": "collection", "entry": [patient_entry]}
        )
        assert_release(bundle.entry[0].resource, release)

        params = Parameters.model_validate(
            {
                "resourceType": "Parameters",
                "parameter": [
                    {"name": "p", "resource": {"resourceType": "Patient", "id": "p-2"}}
                ],
            }
        )
        assert_release(params.parameter[0].resource, release)

        patient = Patient.model_validate(
            {
                "resourceType": "Patient",
                "id": "p-3",
                "contained": [{"resourceType": "Patient", "id": "p-4"}],
            }
        )
        assert_release(patient.contained[0], release)

        org_bundle = {
            "resourceType": "Bundle",
            "type": "collection",
            "entry": [{"resource": ORGANIZATION}],
        }
        if release == "R5":
            try:
                Bundle.model_validate(org_bundle)
            except pydantic.ValidationError:
                pass
            else:
                raise AssertionError("R5 Organization accepted 'address'")
        else:
            org = Bundle.model_validate(org_bundle).entry[0].resource
            assert_release(org, release)
            assert org.address[0].city == "Example City"

    order = sys.argv[1:]
    # Import every release first, then check each one, so that the release
    # imported last cannot win.
    for release in order:
        load(release, "bundle", "Bundle")
    for release in order:
        check(release)
    print("ok")
    """
)


@pytest.mark.parametrize("order", list(itertools.permutations(RELEASES)), ids="-".join)
def test_releases_do_not_share_nested_resource_classes(order):
    result = subprocess.run(
        [sys.executable, "-c", CHECK_SCRIPT, *order],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "ok"


def test_releases_in_one_process():
    """The same checks without a subprocess, for a readable failure."""
    from fhir.resources.bundle import Bundle as R5Bundle
    from fhir.resources.R4B.bundle import Bundle as R4BBundle
    from fhir.resources.STU3.bundle import Bundle as STU3Bundle

    data = {
        "resourceType": "Bundle",
        "type": "collection",
        "entry": [{"resource": {"resourceType": "Patient", "id": "p-1"}}],
    }
    stu3 = STU3Bundle.model_validate(data).entry[0].resource
    r4b = R4BBundle.model_validate(data).entry[0].resource
    r5 = R5Bundle.model_validate(data).entry[0].resource

    assert type(stu3).__module__ == "fhir.resources.STU3.patient"
    assert type(r4b).__module__ == "fhir.resources.R4B.patient"
    assert type(r5).__module__ == "fhir.resources.patient"
