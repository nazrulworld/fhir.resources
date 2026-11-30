# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/SearchParameter
Release: STU3
Version: 3.0.2
Revision: 11917
Last updated: 2019-10-24T11:53:00+11:00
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
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-author'] | /f:#author"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_1(base_settings):
    """No. 1 tests collection for SearchParameter.
    Test File: searchparameter-codesystem-extensions-CodeSystem-author.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-codesystem-extensions-CodeSystem-author.json"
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
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-effectiveDate'] | /f:#effectiveDate"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_2(base_settings):
    """No. 2 tests collection for SearchParameter.
    Test File: searchparameter-codesystem-extensions-CodeSystem-effective.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-codesystem-extensions-CodeSystem-effective.json"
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
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-expirationDate'] | /f:#expirationDate"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_3(base_settings):
    """No. 3 tests collection for SearchParameter.
    Test File: searchparameter-codesystem-extensions-CodeSystem-end.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-codesystem-extensions-CodeSystem-end.json"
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
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-keyWord'] | /f:#keyWord"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_4(base_settings):
    """No. 4 tests collection for SearchParameter.
    Test File: searchparameter-codesystem-extensions-CodeSystem-keyword.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-codesystem-extensions-CodeSystem-keyword.json"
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
    assert inst.xpath == (
        "f:CodeSystem/f:extension[@url='http://hl7.org/fhir/Structure"
        "Definition/codesystem-workflowStatus'] | /f:#workflowStatus"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_5(base_settings):
    """No. 5 tests collection for SearchParameter.
    Test File: searchparameter-codesystem-extensions-CodeSystem-workflow.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-codesystem-extensions-CodeSystem-workflow.json"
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
    assert inst.base[0] == "Condition"
    assert inst.code == "based-on"
    assert inst.description == "Matches on the basedon extension value"
    assert inst.experimental is True
    assert inst.id == "condition-extensions-Condition-based-on"
    assert inst.name == "based-on"
    assert inst.status == "draft"
    assert inst.type == "reference"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/condition-extensions-Condition-based-on"
            }
        ).valueUri
    )
    assert inst.xpath == (
        "f:Condition/f:extension[@url='http://hl7.org/fhir/StructureD"
        "efinition/condition-basedOn'] | f:Condition/f:extension[@url"
        "='http://hl7.org/fhir/StructureDefinition/condition-"
        "basedOn']"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_6(base_settings):
    """No. 6 tests collection for SearchParameter.
    Test File: searchparameter-condition-extensions-Condition-based-on.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-condition-extensions-Condition-based-on.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_6(inst2)


def impl_searchparameter_7(inst):
    assert inst.base[0] == "Condition"
    assert inst.code == "definition"
    assert inst.description == "Matches on the definition extension value"
    assert inst.experimental is True
    assert inst.id == "condition-extensions-Condition-definition"
    assert inst.name == "definition"
    assert inst.status == "draft"
    assert inst.type == "reference"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/condition-extensions-Condition-definition"
            }
        ).valueUri
    )
    assert inst.xpath == (
        "f:Condition/f:extension[@url='http://hl7.org/fhir/StructureD"
        "efinition/condition-definition'] | f:Condition/f:extension[@"
        "url='http://hl7.org/fhir/StructureDefinition/condition-"
        "definition']"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_7(base_settings):
    """No. 7 tests collection for SearchParameter.
    Test File: searchparameter-condition-extensions-Condition-definition.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-condition-extensions-Condition-definition.json"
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
    assert inst.base[0] == "Condition"
    assert inst.code == "part-of"
    assert inst.description == "Matches on the partOf extension value"
    assert inst.experimental is True
    assert inst.id == "condition-extensions-Condition-part-of"
    assert inst.name == "part-of"
    assert inst.status == "draft"
    assert inst.type == "reference"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/SearchParameter/condition-extensions-Condition-part-of"
            }
        ).valueUri
    )
    assert inst.xpath == (
        "f:Condition/f:extension[@url='http://hl7.org/fhir/StructureD"
        "efinition/condition-partOf'] | f:Condition/f:extension[@url="
        "'http://hl7.org/fhir/StructureDefinition/condition-partOf']"
    )
    assert inst.xpathUsage == "normal"


def test_searchparameter_8(base_settings):
    """No. 8 tests collection for SearchParameter.
    Test File: searchparameter-condition-extensions-Condition-part-of.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-condition-extensions-Condition-part-of.json"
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
    assert inst.base[0] == "Device"
    assert inst.code == "din"
    assert inst.description == "The donation identification number (DIN)"
    assert inst.experimental is True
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
    assert inst.xpathUsage == "normal"


def test_searchparameter_9(base_settings):
    """No. 9 tests collection for SearchParameter.
    Test File: searchparameter-device-extensions-Device-din.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-device-extensions-Device-din.json"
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
    assert inst.base[0] == "DiagnosticReport"
    assert inst.code == "assessed-condition"
    assert inst.description == "Condition assessed by genetic test"
    assert inst.experimental is True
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
    assert inst.xpathUsage == "normal"


def test_searchparameter_10(base_settings):
    """No. 10 tests collection for SearchParameter.
    Test File: searchparameter-diagnosticreport-genetic-DiagnosticReport-assessed-condition.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "searchparameter-diagnosticreport-genetic-DiagnosticReport-assessed-condition.json"
    )
    inst = searchparameter.SearchParameter.model_validate_json(filename.read_bytes())
    assert "SearchParameter" == inst.get_resource_type()

    impl_searchparameter_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "SearchParameter" == data["resourceType"]

    inst2 = searchparameter.SearchParameter(**data)
    impl_searchparameter_10(inst2)
