# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/CodeSystem
Release: STU3
Version: 3.0.2
Revision: 11917
Last updated: 2019-10-24T11:53:00+11:00
"""
from .. import codesystem
from .conftest import ExternalValidatorModel


def impl_codesystem_1(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "Type"
    assert (
        inst.concept[0].definition == "A place holder that means any kind of data type"
    )
    assert inst.concept[0].display == "Type"
    assert inst.concept[1].code == "Any"
    assert (
        inst.concept[1].definition == "A place holder that means any kind of resource"
    )
    assert inst.concept[1].display == "Any"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "A type defined by FHIR that is an abstract type"
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 0
    assert inst.id == "abstract-types"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "AbstractType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/abstract-types"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/abstract-types"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_1(base_settings):
    """No. 1 tests collection for CodeSystem.
    Test File: codesystem-codesystem-abstract-types(abstract-types).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-abstract-types(abstract-types).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_1(inst2)


def impl_codesystem_2(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "active"
    assert inst.concept[0].definition == "This account is active and may be used."
    assert inst.concept[0].display == "Active"
    assert inst.concept[1].code == "inactive"
    assert inst.concept[1].definition == (
        "This account is inactive and should not be used to track "
        "financial information."
    )
    assert inst.concept[1].display == "Inactive"
    assert inst.concept[2].code == "entered-in-error"
    assert inst.concept[2].definition == (
        "This instance should not have been part of this patient's " "medical record."
    )
    assert inst.concept[2].display == "Entered in error"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Indicates whether the account is available to be used."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "pa"
    assert inst.id == "account-status"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.715"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "AccountStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-status"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-status"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_2(base_settings):
    """No. 2 tests collection for CodeSystem.
    Test File: codesystem-codesystem-account-status(account-status).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-account-status(account-status).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_2(inst2)


def impl_codesystem_3(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "single"
    assert inst.concept[0].definition == "The action may only be selected one time"
    assert inst.concept[0].display == "Single"
    assert inst.concept[1].code == "multiple"
    assert inst.concept[1].definition == "The action may be selected multiple times"
    assert inst.concept[1].display == "Multiple"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "Defines behavior for an action or a group for how many times"
        " that item may be repeated"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-cardinality-behavior"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.791"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionCardinalityBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-cardinality-behavior"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_3(base_settings):
    """No. 3 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-cardinality-behavior(action-cardinality-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-cardinality-behavior(action-cardinality-behavior).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_3(inst2)


def impl_codesystem_4(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "applicability"
    assert inst.concept[0].definition == (
        "The condition describes whether or not a given action is " "applicable"
    )
    assert inst.concept[0].display == "Applicability"
    assert inst.concept[1].code == "start"
    assert (
        inst.concept[1].definition
        == "The condition is a starting condition for the action"
    )
    assert inst.concept[1].display == "Start"
    assert inst.concept[2].code == "stop"
    assert (
        inst.concept[2].definition
        == "The condition is a stop, or exit condition for the action"
    )
    assert inst.concept[2].display == "Stop"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert (
        inst.description == "Defines the kinds of conditions that can appear on actions"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-condition-kind"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.799"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionConditionKind"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-condition-kind"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-condition-kind"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_4(base_settings):
    """No. 4 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-condition-kind(action-condition-kind).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-condition-kind(action-condition-kind).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_4(inst2)


def impl_codesystem_5(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "visual-group"
    assert inst.concept[0].definition == (
        "Any group marked with this behavior should be displayed as a"
        " visual group to the end user"
    )
    assert inst.concept[0].display == "Visual Group"
    assert inst.concept[1].code == "logical-group"
    assert inst.concept[1].definition == (
        "A group with this behavior logically groups its sub-"
        "elements, and may be shown as a visual group to the end "
        "user, but it is not required to do so"
    )
    assert inst.concept[1].display == "Logical Group"
    assert inst.concept[2].code == "sentence-group"
    assert inst.concept[2].display == "Sentence Group"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Defines organization behavior of a group"
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-grouping-behavior"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.783"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionGroupingBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-grouping-behavior"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-grouping-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_5(base_settings):
    """No. 5 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-grouping-behavior(action-grouping-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-grouping-behavior(action-grouping-behavior).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_5(inst2)


def impl_codesystem_6(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "patient"
    assert (
        inst.concept[0].definition == "The participant is the patient under evaluation"
    )
    assert inst.concept[0].display == "Patient"
    assert inst.concept[1].code == "practitioner"
    assert inst.concept[1].definition == (
        "The participant is a practitioner involved in the patient's " "care"
    )
    assert inst.concept[1].display == "Practitioner"
    assert inst.concept[2].code == "related-person"
    assert (
        inst.concept[2].definition
        == "The participant is a person related to the patient"
    )
    assert inst.concept[2].display == "Related Person"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "The type of participant for the action"
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-participant-type"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.795"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionParticipantType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-participant-type"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-participant-type"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_6(base_settings):
    """No. 6 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-participant-type(action-participant-type).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-participant-type(action-participant-type).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_6(inst2)


def impl_codesystem_7(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "yes"
    assert inst.concept[0].display == "Yes"
    assert inst.concept[1].code == "no"
    assert inst.concept[1].display == "No"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert (
        inst.description
        == "Defines selection frequency behavior for an action or group"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-precheck-behavior"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.789"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionPrecheckBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-precheck-behavior"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-precheck-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_7(base_settings):
    """No. 7 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-precheck-behavior(action-precheck-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-precheck-behavior(action-precheck-behavior).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_7(inst2)


def impl_codesystem_8(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "before-start"
    assert inst.concept[0].definition == (
        "The action must be performed before the start of the related" " action"
    )
    assert inst.concept[0].display == "Before Start"
    assert inst.concept[1].code == "before"
    assert (
        inst.concept[1].definition
        == "The action must be performed before the related action"
    )
    assert inst.concept[1].display == "Before"
    assert inst.concept[2].code == "before-end"
    assert inst.concept[2].definition == (
        "The action must be performed before the end of the related " "action"
    )
    assert inst.concept[2].display == "Before End"
    assert inst.concept[3].code == "concurrent-with-start"
    assert inst.concept[3].definition == (
        "The action must be performed concurrent with the start of "
        "the related action"
    )
    assert inst.concept[3].display == "Concurrent With Start"
    assert inst.concept[4].code == "concurrent"
    assert inst.concept[4].definition == (
        "The action must be performed concurrent with the related " "action"
    )
    assert inst.concept[4].display == "Concurrent"
    assert inst.concept[5].code == "concurrent-with-end"
    assert inst.concept[5].definition == (
        "The action must be performed concurrent with the end of the " "related action"
    )
    assert inst.concept[5].display == "Concurrent With End"
    assert inst.concept[6].code == "after-start"
    assert inst.concept[6].definition == (
        "The action must be performed after the start of the related " "action"
    )
    assert inst.concept[6].display == "After Start"
    assert inst.concept[7].code == "after"
    assert (
        inst.concept[7].definition
        == "The action must be performed after the related action"
    )
    assert inst.concept[7].display == "After"
    assert inst.concept[8].code == "after-end"
    assert inst.concept[8].definition == (
        "The action must be performed after the end of the related " "action"
    )
    assert inst.concept[8].display == "After End"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Defines the types of relationships between actions"
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-relationship-type"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.797"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionRelationshipType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-relationship-type"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-relationship-type"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_8(base_settings):
    """No. 8 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-relationship-type(action-relationship-type).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-relationship-type(action-relationship-type).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_8(inst2)


def impl_codesystem_9(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "must"
    assert inst.concept[0].definition == (
        "An action with this behavior must be included in the actions"
        " processed by the end user; the end user may not choose not "
        "to include this action"
    )
    assert inst.concept[0].display == "Must"
    assert inst.concept[1].code == "could"
    assert inst.concept[1].definition == (
        "An action with this behavior may be included in the set of "
        "actions processed by the end user"
    )
    assert inst.concept[1].display == "Could"
    assert inst.concept[2].code == "must-unless-documented"
    assert inst.concept[2].definition == (
        "An action with this behavior must be included in the set of "
        "actions processed by the end user, unless the end user "
        "provides documentation as to why the action was not included"
    )
    assert inst.concept[2].display == "Must Unless Documented"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "Defines requiredness behavior for selecting an action or an " "action group"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-required-behavior"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.787"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionRequiredBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-required-behavior"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-required-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_9(base_settings):
    """No. 9 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-required-behavior(action-required-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-required-behavior(action-required-behavior).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_9(inst2)


def impl_codesystem_10(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "any"
    assert inst.concept[0].definition == (
        "Any number of the actions in the group may be chosen, from " "zero to all"
    )
    assert inst.concept[0].display == "Any"
    assert inst.concept[1].code == "all"
    assert inst.concept[1].definition == (
        "All the actions in the group must be selected as a single " "unit"
    )
    assert inst.concept[1].display == "All"
    assert inst.concept[2].code == "all-or-none"
    assert inst.concept[2].definition == (
        "All the actions in the group are meant to be chosen as a "
        "single unit: either all must be selected by the end user, or"
        " none may be selected"
    )
    assert inst.concept[2].display == "All Or None"
    assert inst.concept[3].code == "exactly-one"
    assert inst.concept[3].definition == (
        "The end user must choose one and only one of the selectable "
        "actions in the group. The user may not choose none of the "
        "actions in the group"
    )
    assert inst.concept[3].display == "Exactly One"
    assert inst.concept[4].code == "at-most-one"
    assert inst.concept[4].definition == (
        "The end user may choose zero or at most one of the actions " "in the group"
    )
    assert inst.concept[4].display == "At Most One"
    assert inst.concept[5].code == "one-or-more"
    assert inst.concept[5].definition == (
        "The end user must choose a minimum of one, and as many "
        "additional as desired"
    )
    assert inst.concept[5].display == "One Or More"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Defines selection behavior of a group"
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-ballot-status"
            }
        ).valueUri
    )
    assert inst.extension[0].valueString == "Informative"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[1].valueInteger == 2
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-selection-behavior"
    assert (
        inst.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier.value == "urn:oid:2.16.840.1.113883.4.642.1.785"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert inst.name == "ActionSelectionBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-selection-behavior"}
        ).valueUri
    )
    assert (
        inst.valueSet
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-selection-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_codesystem_10(base_settings):
    """No. 10 tests collection for CodeSystem.
    Test File: codesystem-codesystem-action-selection-behavior(action-selection-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-codesystem-action-selection-behavior(action-selection-behavior).json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_10(inst2)
