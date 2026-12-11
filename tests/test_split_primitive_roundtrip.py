"""Round-trip tests for repeating primitives whose entries are split between
the value list and the ``_element`` extension list (#97), with non-ASCII text.

FHIR JSON keeps a repeating primitive in two parallel arrays, for example
``"line": [null, "1 Example Road"]`` and ``"_line": [{...}, null]``. An entry
may carry extensions and no value. Address parts coded with the ISO 21090
ADXP extensions, as several national implementation guides do, look like this.

All data below is synthetic.
"""

import importlib.metadata
import re

import lxml.etree
import pytest

from fhir.resources.organization import Organization as R5Organization
from fhir.resources.patient import Patient as R5Patient
from fhir.resources.R4B.organization import Organization as R4BOrganization
from fhir.resources.R4B.patient import Patient as R4BPatient

from .conftest import FHIR_XSD_DIR

__author__ = "onepunchmed"

ADXP = "http://hl7.org/fhir/StructureDefinition/iso21090-ADXP-"


def _fhir_core_version():
    raw = importlib.metadata.version("fhir-core")
    return tuple(int(part) for part in re.findall(r"\d+", raw)[:3])


# Loading XML in which a repeating primitive has only extensions was fixed in
# fhir-core after 1.1.13 (nazrulworld/fhir-core#40).
needs_xml_fix = pytest.mark.skipif(
    _fhir_core_version() <= (1, 1, 13),
    reason="needs fhir-core newer than 1.1.13 (fhir-core#40)",
)


def _street_ext(street, number):
    return {
        "extension": [
            {"url": ADXP + "streetName", "valueString": street},
            {"url": ADXP + "houseNumber", "valueString": number},
        ]
    }


ISSUE_97_ORGANIZATION = {
    "resourceType": "Organization",
    "id": "org-97",
    "name": "Example Clinic",
    "address": [
        {
            "line": [None],
            "_line": [_street_ext("Example Avenue", "80")],
            "city": "Example City",
        }
    ],
}

PATIENT = {
    "resourceType": "Patient",
    "id": "pat-unicode",
    "name": [
        {"text": "範例 測試", "family": "範例", "given": ["測試"]},
        {"text": "Zoë Müller", "family": "Müller", "given": ["Zoë"]},
    ],
    "address": [
        {
            "text": "示範市示範區示範路1號",
            "line": [None, "示範路1號"],
            "_line": [_street_ext("示範路", "1號"), None],
            "city": "示範市",
            "district": "示範區",
            "postalCode": "100",
        }
    ],
}

PATIENTS = [R4BPatient, R5Patient]


def _assert_patient(patient):
    assert patient.name[0].family == "範例"
    assert patient.name[1].given == ["Zoë"]
    address = patient.address[0]
    assert address.text == "示範市示範區示範路1號"
    assert address.line == [None, "示範路1號"]
    assert address.line__ext[1] is None
    values = [ext.valueString for ext in address.line__ext[0].extension]
    assert values == ["示範路", "1號"]


def test_issue_97_r4b_organization_accepts_split_line():
    org = R4BOrganization.model_validate(ISSUE_97_ORGANIZATION)
    assert org.address[0].line == [None]
    assert org.address[0].line__ext[0].extension[0].valueString == "Example Avenue"
    again = R4BOrganization.model_validate_json(org.model_dump_json())
    assert again == org


def test_issue_97_r5_organization_contact_accepts_split_line():
    data = {
        "resourceType": "Organization",
        "id": "org-97",
        "contact": [{"address": ISSUE_97_ORGANIZATION["address"][0]}],
    }
    org = R5Organization.model_validate(data)
    ext = org.contact[0].address.line__ext[0]
    assert ext.extension[1].valueString == "80"
    assert R5Organization.model_validate_json(org.model_dump_json()) == org


@pytest.mark.parametrize("klass", PATIENTS, ids=["R4B", "R5"])
def test_split_line_json_roundtrip(klass):
    patient = klass.model_validate(PATIENT)
    _assert_patient(patient)

    dumped = patient.model_dump_json()
    # Non-ASCII text is written as is, not as \\u escapes.
    assert "示範路1號" in dumped
    again = klass.model_validate_json(dumped)
    _assert_patient(again)
    assert again == patient


@pytest.mark.parametrize("klass", PATIENTS, ids=["R4B", "R5"])
def test_split_line_yaml_roundtrip(klass):
    patient = klass.model_validate(PATIENT)
    again = klass.model_validate_yaml(patient.model_dump_yaml())
    _assert_patient(again)
    assert again == patient


@pytest.mark.parametrize("klass", PATIENTS, ids=["R4B", "R5"])
def test_split_line_xml_keeps_entry_order(klass):
    """The extension-only entry is written first and keeps no value."""
    xml = klass.model_validate(PATIENT).model_dump_xml(xml_declaration=False)
    root = lxml.etree.fromstring(xml)
    ns = {"f": "http://hl7.org/fhir"}
    lines = root.findall("f:address/f:line", ns)
    assert len(lines) == 2
    assert lines[0].get("value") is None
    assert len(lines[0].findall("f:extension", ns)) == 2
    assert lines[1].get("value") == "示範路1號"


def test_split_line_xml_is_schema_valid():
    xml = R5Patient.model_validate(PATIENT).model_dump_xml(xml_declaration=False)
    schema = lxml.etree.XMLSchema(file=(FHIR_XSD_DIR / "patient.xsd").as_uri())
    schema.assertValid(lxml.etree.fromstring(xml))


@needs_xml_fix
@pytest.mark.parametrize("klass", PATIENTS, ids=["R4B", "R5"])
def test_split_line_xml_roundtrip(klass):
    patient = klass.model_validate(PATIENT)
    again = klass.model_validate_xml(patient.model_dump_xml())
    _assert_patient(again)
    assert again == patient


@needs_xml_fix
def test_issue_97_extension_only_line_xml_roundtrip():
    org = R4BOrganization.model_validate(ISSUE_97_ORGANIZATION)
    again = R4BOrganization.model_validate_xml(org.model_dump_xml())
    assert again.address[0].line__ext[0].extension[0].valueString == ("Example Avenue")
