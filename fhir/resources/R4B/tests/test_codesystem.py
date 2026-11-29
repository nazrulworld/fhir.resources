# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/CodeSystem
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import codesystem
from .conftest import ExternalValidatorModel


def impl_codesystem_1(inst):
    assert inst.caseSensitive is True
    assert inst.concept[0].code == "0.01"
    assert inst.concept[0].definition == "Oldest archived version of FHIR."
    assert inst.concept[0].display == "0.01"
    assert inst.concept[1].code == "0.05"
    assert inst.concept[1].definition == "1st Draft for Comment (Sept 2012 Ballot)."
    assert inst.concept[1].display == "0.05"
    assert inst.concept[2].code == "0.06"
    assert inst.concept[2].definition == "2nd Draft for Comment (January 2013 Ballot)."
    assert inst.concept[2].display == "0.06"
    assert inst.concept[3].code == "0.11"
    assert inst.concept[3].definition == "DSTU 1 Ballot version."
    assert inst.concept[3].display == "0.11"
    assert inst.concept[4].code == "0.0.80"
    assert inst.concept[4].definition == "DSTU 1 Official version."
    assert inst.concept[4].display == "0.0.80"
    assert inst.concept[5].code == "0.0.81"
    assert inst.concept[5].definition == "DSTU 1 Official version Technical Errata #1."
    assert inst.concept[5].display == "0.0.81"
    assert inst.concept[6].code == "0.0.82"
    assert inst.concept[6].definition == "DSTU 1 Official version Technical Errata #2."
    assert inst.concept[6].display == "0.0.82"
    assert inst.concept[7].code == "0.4.0"
    assert inst.concept[7].definition == "Draft For Comment (January 2015 Ballot)."
    assert inst.concept[7].display == "0.4.0"
    assert inst.concept[8].code == "0.5.0"
    assert inst.concept[8].definition == "DSTU 2 Ballot version (May 2015 Ballot)."
    assert inst.concept[8].display == "0.5.0"
    assert inst.concept[9].code == "1.0.0"
    assert inst.concept[9].definition == "DSTU 2 QA Preview + CQIF Ballot (Sep 2015)."
    assert inst.concept[9].display == "1.0.0"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.description == "All published FHIR Versions."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "vocab"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "normative"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-normative-version"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "4.0.0"
    assert (
        inst.extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[3].valueInteger == 5
    assert inst.id == "FHIR-version"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.1310"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T12:47:40.239+10:00"}
        ).valueInstant
    )
    assert inst.name == "FHIRVersion"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "FHIRVersion"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/FHIR-version"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/FHIR-version"
    assert inst.version == "4.3.0"


def test_codesystem_1(base_settings):
    """No. 1 tests collection for CodeSystem.
    Test File: codesystem-FHIR-version.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-FHIR-version.json"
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
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "A list of the base types defined by this version of the FHIR"
        " specification - types that are defined, but for which only "
        "specializations actually are created."
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/valueset-special-status"
            }
        ).valueUri
    )
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "normative"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-normative-version"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "4.0.0"
    assert (
        inst.extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[3].valueInteger == 5
    assert (
        inst.extension[4].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[4].valueCode == "fhir"
    assert inst.id == "abstract-types"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T12:47:40.239+10:00"}
        ).valueInstant
    )
    assert inst.name == "AbstractType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "AbstractType"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/abstract-types"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_codesystem_2(base_settings):
    """No. 2 tests collection for CodeSystem.
    Test File: codesystem-abstract-types.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-abstract-types.json"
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
    assert inst.concept[3].code == "on-hold"
    assert inst.concept[3].definition == "This account is on hold."
    assert inst.concept[3].display == "On Hold"
    assert inst.concept[4].code == "unknown"
    assert inst.concept[4].definition == "The account status is unknown."
    assert inst.concept[4].display == "Unknown"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-17T07:06:13+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Indicates whether the account is available to be used."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "pa"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 2
    assert inst.id == "account-status"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.727"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "AccountStatus"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-status"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-status"
    assert inst.version == "4.3.0"


def test_codesystem_3(base_settings):
    """No. 3 tests collection for CodeSystem.
    Test File: codesystem-account-status.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-account-status.json"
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
    assert inst.concept[0].code == "single"
    assert inst.concept[0].definition == "The action may only be selected one time."
    assert inst.concept[0].display == "Single"
    assert inst.concept[1].code == "multiple"
    assert inst.concept[1].definition == "The action may be selected multiple times."
    assert inst.concept[1].display == "Multiple"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "Defines behavior for an action or a group for how many times"
        " that item may be repeated."
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 3
    assert inst.id == "action-cardinality-behavior"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.808"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionCardinalityBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionCardinalityBehavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-cardinality-behavior"
    assert inst.version == "4.3.0"


def test_codesystem_4(base_settings):
    """No. 4 tests collection for CodeSystem.
    Test File: codesystem-action-cardinality-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-action-cardinality-behavior.json"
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
    assert inst.concept[0].code == "send-message"
    assert inst.concept[0].definition == (
        "The action indicates that a particular message should be "
        "sent to a participant in the process."
    )
    assert inst.concept[0].display == "Send a message"
    assert inst.concept[1].code == "collect-information"
    assert inst.concept[1].definition == (
        "The action indicates that information should be collected "
        "from a participant in the process."
    )
    assert inst.concept[1].display == "Collect information"
    assert inst.concept[2].code == "prescribe-medication"
    assert inst.concept[2].definition == (
        "The action indicates that a particular medication should be "
        "prescribed to the patient."
    )
    assert inst.concept[2].display == "Prescribe a medication"
    assert inst.concept[3].code == "recommend-immunization"
    assert inst.concept[3].definition == (
        "The action indicates that a particular immunization should " "be performed."
    )
    assert inst.concept[3].display == "Recommend an immunization"
    assert inst.concept[4].code == "order-service"
    assert inst.concept[4].definition == (
        "The action indicates that a particular service should be " "provided."
    )
    assert inst.concept[4].display == "Order a service"
    assert inst.concept[5].code == "propose-diagnosis"
    assert inst.concept[5].definition == (
        "The action indicates that a particular diagnosis should be " "proposed."
    )
    assert inst.concept[5].display == "Propose a diagnosis"
    assert inst.concept[6].code == "record-detected-issue"
    assert inst.concept[6].definition == (
        "The action indicates that a particular detected issue should" " be recorded."
    )
    assert inst.concept[6].display == "Record a detected issue"
    assert inst.concept[7].code == "record-inference"
    assert inst.concept[7].definition == (
        "The action indicates that a particular inference should be " "recorded."
    )
    assert inst.concept[7].display == "Record an inference"
    assert inst.concept[8].code == "report-flag"
    assert inst.concept[8].definition == (
        "The action indicates that a particular flag should be " "reported."
    )
    assert inst.concept[8].display == "Report a flag"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Provides examples of actions to be performed."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "draft"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 1
    assert inst.id == "action-code"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.0"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionCode"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionCode"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/action-code"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-code"
    assert inst.version == "4.3.0"


def test_codesystem_5(base_settings):
    """No. 5 tests collection for CodeSystem.
    Test File: codesystem-action-code.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-action-code.json"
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
    assert inst.concept[0].code == "applicability"
    assert inst.concept[0].definition == (
        "The condition describes whether or not a given action is " "applicable."
    )
    assert inst.concept[0].display == "Applicability"
    assert inst.concept[1].code == "start"
    assert (
        inst.concept[1].definition
        == "The condition is a starting condition for the action."
    )
    assert inst.concept[1].display == "Start"
    assert inst.concept[2].code == "stop"
    assert (
        inst.concept[2].definition
        == "The condition is a stop, or exit condition for the action."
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
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert (
        inst.description
        == "Defines the kinds of conditions that can appear on actions."
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 3
    assert inst.id == "action-condition-kind"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.816"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionConditionKind"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionConditionKind"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-condition-kind"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-condition-kind"
    assert inst.version == "4.3.0"


def test_codesystem_6(base_settings):
    """No. 6 tests collection for CodeSystem.
    Test File: codesystem-action-condition-kind.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-condition-kind.json"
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
    assert inst.concept[0].code == "visual-group"
    assert inst.concept[0].definition == (
        "Any group marked with this behavior should be displayed as a"
        " visual group to the end user."
    )
    assert inst.concept[0].display == "Visual Group"
    assert inst.concept[1].code == "logical-group"
    assert inst.concept[1].definition == (
        "A group with this behavior logically groups its sub-"
        "elements, and may be shown as a visual group to the end "
        "user, but it is not required to do so."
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
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Defines organization behavior of a group."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 3
    assert inst.id == "action-grouping-behavior"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.800"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionGroupingBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionGroupingBehavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-grouping-behavior"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-grouping-behavior"
    assert inst.version == "4.3.0"


def test_codesystem_7(base_settings):
    """No. 7 tests collection for CodeSystem.
    Test File: codesystem-action-grouping-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-grouping-behavior.json"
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
    assert inst.concept[0].code == "patient"
    assert (
        inst.concept[0].definition == "The participant is the patient under evaluation."
    )
    assert inst.concept[0].display == "Patient"
    assert inst.concept[1].code == "practitioner"
    assert inst.concept[1].definition == (
        "The participant is a practitioner involved in the patient's " "care."
    )
    assert inst.concept[1].display == "Practitioner"
    assert inst.concept[2].code == "related-person"
    assert (
        inst.concept[2].definition
        == "The participant is a person related to the patient."
    )
    assert inst.concept[2].display == "Related Person"
    assert inst.concept[3].code == "device"
    assert inst.concept[3].definition == (
        "The participant is a system or device used in the care of " "the patient."
    )
    assert inst.concept[3].display == "Device"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == "The type of participant for the action."
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 3
    assert inst.id == "action-participant-type"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.812"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionParticipantType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionParticipantType"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-participant-type"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-participant-type"
    assert inst.version == "4.3.0"


def test_codesystem_8(base_settings):
    """No. 8 tests collection for CodeSystem.
    Test File: codesystem-action-participant-type.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-participant-type.json"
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
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert (
        inst.description
        == "Defines selection frequency behavior for an action or group."
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 3
    assert inst.id == "action-precheck-behavior"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.806"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionPrecheckBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionPrecheckBehavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-precheck-behavior"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-precheck-behavior"
    assert inst.version == "4.3.0"


def test_codesystem_9(base_settings):
    """No. 9 tests collection for CodeSystem.
    Test File: codesystem-action-precheck-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-precheck-behavior.json"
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
    assert inst.concept[0].code == "off-pathway"
    assert inst.concept[0].definition == (
        "The action should be performed because the patient was "
        "determined to be off pathway."
    )
    assert inst.concept[0].display == "Off pathway"
    assert inst.concept[1].code == "risk-assessment"
    assert inst.concept[1].definition == (
        "The action should be performed based on a particular risk " "assessment."
    )
    assert inst.concept[1].display == "Risk assessment"
    assert inst.concept[2].code == "care-gap"
    assert inst.concept[2].definition == (
        "The action should be performed to address a detected care " "gap."
    )
    assert inst.concept[2].display == "Care gap detected"
    assert inst.concept[3].code == "drug-drug-interaction"
    assert inst.concept[3].definition == (
        "The action should be performed to address a detected "
        "potential drug-drug interaction."
    )
    assert inst.concept[3].display == "Drug-drug interaction"
    assert inst.concept[4].code == "quality-measure"
    assert inst.concept[4].definition == (
        "The action should be performed to bring the patient's care "
        "in line with a quality measure."
    )
    assert inst.concept[4].display == "Quality measure"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert (
        inst.description == "Provides examples of reasons for actions to be performed."
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[0].valueCode == "cds"
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "draft"
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[2].valueInteger == 1
    assert inst.id == "action-reason-code"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.1.0"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2022-05-28T13:47:40.239+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionReasonCode"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "ActionReasonCode"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/action-reason-code"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-reason-code"
    assert inst.version == "4.3.0"


def test_codesystem_10(base_settings):
    """No. 10 tests collection for CodeSystem.
    Test File: codesystem-action-reason-code.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-action-reason-code.json"
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_10(inst2)
