# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/SearchParameter
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import searchparameter
from .conftest import ExternalValidatorModel


def impl_searchparameter_1(inst):
    assert inst.code == "author"
    assert inst.description == "Optional Extensions Element"
    assert inst.experimental is True
    assert inst.id == "codesystem-extensions-CodeSystem-author"
    assert inst.name == "author"
    assert inst.status == "draft"
    assert inst.type == "string"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/codesystem-extensions-CodeSystem-author"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-author'] | /f:#author"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_1(base_settings):
    """No. 1 tests collection for SearchParameter.
    Test File: codesystem-extensions-CodeSystem-author.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-extensions-CodeSystem-author.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_1(inst2)


def impl_searchparameter_2(inst):
    assert inst.code == "effective"
    assert inst.description == "Optional Extensions Element"
    assert inst.experimental is True
    assert inst.id == "codesystem-extensions-CodeSystem-effective"
    assert inst.name == "effective"
    assert inst.status == "draft"
    assert inst.type == "date"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/codesystem-extensions-CodeSystem-effective"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-effectiveDate'] | /f:#effectiveDate"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_2(base_settings):
    """No. 2 tests collection for SearchParameter.
    Test File: codesystem-extensions-CodeSystem-effective.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-extensions-CodeSystem-effective.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_2(inst2)


def impl_searchparameter_3(inst):
    assert inst.code == "end"
    assert inst.description == "Optional Extensions Element"
    assert inst.experimental is True
    assert inst.id == "codesystem-extensions-CodeSystem-end"
    assert inst.name == "end"
    assert inst.status == "draft"
    assert inst.type == "date"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/codesystem-extensions-CodeSystem-end"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-expirationDate'] | /f:#expirationDate"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_3(base_settings):
    """No. 3 tests collection for SearchParameter.
    Test File: codesystem-extensions-CodeSystem-end.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-extensions-CodeSystem-end.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_3(inst2)


def impl_searchparameter_4(inst):
    assert inst.code == "keyword"
    assert inst.description == "Optional Extensions Element"
    assert inst.experimental is True
    assert inst.id == "codesystem-extensions-CodeSystem-keyword"
    assert inst.name == "keyword"
    assert inst.status == "draft"
    assert inst.type == "string"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/codesystem-extensions-CodeSystem-keyword"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-keyWord'] | /f:#keyWord"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_4(base_settings):
    """No. 4 tests collection for SearchParameter.
    Test File: codesystem-extensions-CodeSystem-keyword.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-extensions-CodeSystem-keyword.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_4(inst2)


def impl_searchparameter_5(inst):
    assert inst.code == "workflow"
    assert inst.description == "Optional Extensions Element"
    assert inst.experimental is True
    assert inst.id == "codesystem-extensions-CodeSystem-workflow"
    assert inst.name == "workflow"
    assert inst.status == "draft"
    assert inst.type == "token"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/codesystem-extensions-CodeSystem-workflow"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-workflowStatus'] | /f:#workflowStatus"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_5(base_settings):
    """No. 5 tests collection for SearchParameter.
    Test File: codesystem-extensions-CodeSystem-workflow.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-extensions-CodeSystem-workflow.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_5(inst2)


def impl_searchparameter_6(inst):
    assert inst.base[0] == "Device"
    assert inst.code == "din"
    assert inst.description == "The donation identification number (DIN)"
    assert inst.experimental is True
    assert inst.expression == (
        "Device.extension('http://hl7.org/fhir/SearchParameter/device"
        "-extensions-Device-din')"
    )
    assert inst.id == "device-extensions-Device-din"
    assert inst.name == "din"
    assert inst.status == "draft"
    assert inst.type == "token"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/device-extensions-Device-din"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpathUsage == "normal"


def test_searchparameter_6(base_settings):
    """No. 6 tests collection for SearchParameter.
    Test File: device-extensions-Device-din.json
    """
    filename = base_settings["unittest_data_dir"] / "device-extensions-Device-din.json"
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_6(inst2)


def impl_searchparameter_7(inst):
    assert inst.base[0] == "DiagnosticReport"
    assert inst.code == "assessed-condition"
    assert inst.description == "Condition assessed by genetic test"
    assert inst.experimental is True
    assert inst.expression == (
        "DiagnosticReport.extension('http://hl7.org/fhir/StructureDef"
        "inition/DiagnosticReport-geneticsAssessedCondition')"
    )
    assert inst.id == "diagnosticreport-genetic-DiagnosticReport-assessed-condition"
    assert inst.name == "assessed-condition"
    assert inst.status == "draft"
    assert inst.type == "reference"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/diagnosticreport-genetic-DiagnosticReport-assessed-condition"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpathUsage == "normal"


def test_searchparameter_7(base_settings):
    """No. 7 tests collection for SearchParameter.
    Test File: diagnosticreport-genetic-DiagnosticReport-assessed-condition.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "diagnosticreport-genetic-DiagnosticReport-assessed-condition.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_7(inst2)


def impl_searchparameter_8(inst):
    assert inst.base[0] == "Observation"
    assert inst.code == "amino-acid-change"
    assert inst.description == "HGVS Protein Change"
    assert inst.experimental is True
    assert inst.expression == (
        "Observation.extension('http://hl7.org/fhir/StructureDefiniti"
        "on/observation-geneticsAminoAcidChangeName')"
    )
    assert inst.id == "observation-genetic-Observation-amino-acid-change"
    assert inst.name == "amino-acid-change"
    assert inst.status == "draft"
    assert inst.type == "string"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/observation-genetic-Observation-amino-acid-change"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpathUsage == "normal"


def test_searchparameter_8(base_settings):
    """No. 8 tests collection for SearchParameter.
    Test File: observation-genetic-Observation-amino-acid-change.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-genetic-Observation-amino-acid-change.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_8(inst2)


def impl_searchparameter_9(inst):
    assert inst.base[0] == "Observation"
    assert inst.code == "dna-variant"
    assert inst.description == "HGVS DNA variant"
    assert inst.experimental is True
    assert inst.expression == (
        "Observation.extension('http://hl7.org/fhir/StructureDefiniti"
        "on/observation-geneticsDnaVariant')"
    )
    assert inst.id == "observation-genetic-Observation-dna-variant"
    assert inst.name == "dna-variant"
    assert inst.status == "draft"
    assert inst.type == "string"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/observation-genetic-Observation-dna-variant"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpathUsage == "normal"


def test_searchparameter_9(base_settings):
    """No. 9 tests collection for SearchParameter.
    Test File: observation-genetic-Observation-dna-variant.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-genetic-Observation-dna-variant.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_9(inst2)


def impl_searchparameter_10(inst):
    assert inst.base[0] == "Observation"
    assert inst.code == "gene-amino-acid-change"
    assert inst.description == "HGNC gene symbol and HGVS Protein change"
    assert inst.experimental is True
    assert inst.expression == (
        "Observation.extension('http://hl7.org/fhir/StructureDefiniti"
        "on/observation-geneticsAminoAcidChangeName')"
    )
    assert inst.id == "observation-genetic-Observation-gene-amino-acid-change"
    assert inst.name == "gene-amino-acid-change"
    assert inst.status == "draft"
    assert inst.type == "string"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/observation-genetic-Observation-gene-amino-acid-change"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"
    assert inst.xpathUsage == "normal"


def test_searchparameter_10(base_settings):
    """No. 10 tests collection for SearchParameter.
    Test File: observation-genetic-Observation-gene-amino-acid-change.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-genetic-Observation-gene-amino-acid-change.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_10(inst2)
