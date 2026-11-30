# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/CodeSystem
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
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
    assert inst.concept[4].code == "0.0"
    assert inst.concept[4].concept[0].code == "0.0.80"
    assert inst.concept[4].concept[0].definition == "DSTU 1 Official version."
    assert inst.concept[4].concept[0].display == "0.0.80"
    assert inst.concept[4].concept[1].code == "0.0.81"
    assert (
        inst.concept[4].concept[1].definition
        == "DSTU 1 Official version Technical Errata #1."
    )
    assert inst.concept[4].concept[1].display == "0.0.81"
    assert inst.concept[4].concept[2].code == "0.0.82"
    assert (
        inst.concept[4].concept[2].definition
        == "DSTU 1 Official version Technical Errata #2."
    )
    assert inst.concept[4].concept[2].display == "0.0.82"
    assert inst.concept[4].definition == "DSTU 1 version."
    assert inst.concept[4].display == "0.0"
    assert inst.concept[5].code == "0.4"
    assert inst.concept[5].concept[0].code == "0.4.0"
    assert (
        inst.concept[5].concept[0].definition
        == "Draft For Comment (January 2015 Ballot)."
    )
    assert inst.concept[5].concept[0].display == "0.4.0"
    assert inst.concept[5].definition == "January 2015 Ballot."
    assert inst.concept[5].display == "0.4"
    assert inst.concept[6].code == "0.5"
    assert inst.concept[6].concept[0].code == "0.5.0"
    assert (
        inst.concept[6].concept[0].definition
        == "DSTU 2 Ballot version (May 2015 Ballot)."
    )
    assert inst.concept[6].concept[0].display == "0.5.0"
    assert inst.concept[6].definition == "May 2015 Ballot."
    assert inst.concept[6].display == "0.5"
    assert inst.concept[7].code == "1.0"
    assert inst.concept[7].concept[0].code == "1.0.0"
    assert (
        inst.concept[7].concept[0].definition
        == "DSTU 2 QA Preview + CQIF Ballot (Sep 2015)."
    )
    assert inst.concept[7].concept[0].display == "1.0.0"
    assert inst.concept[7].concept[1].code == "1.0.1"
    assert inst.concept[7].concept[1].definition == "DSTU 2 (Official version)."
    assert inst.concept[7].concept[1].display == "1.0.1"
    assert inst.concept[7].concept[2].code == "1.0.2"
    assert (
        inst.concept[7].concept[2].definition
        == "DSTU 2 (Official version) with 1 technical errata."
    )
    assert inst.concept[7].concept[2].display == "1.0.2"
    assert inst.concept[7].definition == "DSTU 2 version."
    assert inst.concept[7].display == "1.0"
    assert inst.concept[8].code == "1.1"
    assert inst.concept[8].concept[0].code == "1.1.0"
    assert (
        inst.concept[8].concept[0].definition
        == "GAO Ballot + draft changes to main FHIR standard."
    )
    assert inst.concept[8].concept[0].display == "1.1.0"
    assert inst.concept[8].definition == "GAO Ballot version."
    assert inst.concept[8].display == "1.1"
    assert inst.concept[9].code == "1.4"
    assert inst.concept[9].concept[0].code == "1.4.0"
    assert (
        inst.concept[9].concept[0].definition
        == "CQF on FHIR Ballot + Connectathon 12 (Montreal)."
    )
    assert inst.concept[9].concept[0].display == "1.4.0"
    assert inst.concept[9].definition == "Connectathon 12 (Montreal) version."
    assert inst.concept[9].display == "1.4"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.1310"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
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
    assert inst.version == "5.0.0"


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
    assert inst.concept[0].code == "patient"
    assert inst.concept[0].definition == (
        "This (aggregated) balance is expected to be paid by the " "Patient"
    )
    assert inst.concept[0].display == "Patient"
    assert inst.concept[1].code == "insurance"
    assert inst.concept[1].definition == (
        "This (aggregated) balance is expected to be paid by " "Insurance coverage(s)"
    )
    assert inst.concept[1].display == "Insurance"
    assert inst.concept[2].code == "total"
    assert inst.concept[2].definition == "There is no aggregation on this balance"
    assert inst.concept[2].display == "Total"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "Indicates who is expected to pay a part of the account " "balance."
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
    assert inst.extension[2].valueInteger == 0
    assert inst.id == "account-aggregate"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.2065"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountAggregate"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Account Aggregate"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-aggregate"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-aggregate"
    assert inst.version == "5.0.0"


def test_codesystem_2(base_settings):
    """No. 2 tests collection for CodeSystem.
    Test File: codesystem-account-aggregate.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-account-aggregate.json"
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
    assert inst.concept[0].code == "current"
    assert inst.concept[0].definition == "This balance is the current balance"
    assert inst.concept[0].display == "Current"
    assert inst.concept[1].code == "30"
    assert inst.concept[1].definition == "This balance is outstanding over 30 days"
    assert inst.concept[1].display == "30 day"
    assert inst.concept[2].code == "60"
    assert inst.concept[2].definition == "This balance is outstanding over 60 days"
    assert inst.concept[2].display == "60 day"
    assert inst.concept[3].code == "90"
    assert inst.concept[3].definition == "This balance is outstanding over 90 days"
    assert inst.concept[3].display == "90 day"
    assert inst.concept[4].code == "120"
    assert inst.concept[4].definition == "This balance is outstanding over 120 days"
    assert inst.concept[4].display == "120 day"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Indicates the account balance's age"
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
    assert inst.extension[2].valueInteger == 0
    assert inst.id == "account-balance-term"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.2064"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountBalanceTerm"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Account Balance Term"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-balance-term"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-payment-terms"
    assert inst.version == "5.0.0"


def test_codesystem_3(base_settings):
    """No. 3 tests collection for CodeSystem.
    Test File: codesystem-account-balance-term.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-account-balance-term.json"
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
    assert inst.concept[0].code == "open"
    assert inst.concept[0].definition == (
        "The account is open for charging transactions " "(account.status is active)"
    )
    assert inst.concept[0].display == "Open"
    assert inst.concept[1].code == "carecomplete-notbilled"
    assert inst.concept[1].display == "CareComplete/Not Billed"
    assert inst.concept[2].code == "billing"
    assert inst.concept[2].display == "Billing"
    assert inst.concept[3].code == "closed-baddebt"
    assert inst.concept[3].definition == (
        "The balance of this debt has not been able to be recovered, "
        "and the organization has decided not to persue debt "
        "recovery. (account.status is in-active)"
    )
    assert inst.concept[3].display == "Closed-Bad Debt"
    assert inst.concept[4].code == "closed-voided"
    assert inst.concept[4].definition == (
        "The account was not created in error, however the "
        "organization has decided that it will not be charging any "
        "transactions associated. (account.status is i n-active)"
    )
    assert inst.concept[4].display == "Closed-Voided"
    assert inst.concept[5].code == "closed-completed"
    assert inst.concept[5].definition == (
        "The account is closed and all charges are processed and "
        "accounted for. (account.status is i n-active)"
    )
    assert inst.concept[5].display == "Closed-Completed"
    assert inst.concept[6].code == "closed-combined"
    assert inst.concept[6].definition == (
        "This account has been merged into another account, all "
        "charged have been migrated. This account should no longer be"
        " used, and will not be billed. (account.status is i "
        "n-active)"
    )
    assert inst.concept[6].display == "Closed-Combined"
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-05-26"}
        ).valueDateTime
    )
    assert inst.description == (
        "Indicates whether the account is available to be used for " "billing purposes."
    )
    assert inst.experimental is True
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
    assert inst.extension[2].valueInteger == 0
    assert inst.id == "account-billing-status"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.2063"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountBillingStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Example Account Billing Statuses"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-billing-status"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-billing-status"
    assert inst.version == "5.0.0"


def test_codesystem_4(base_settings):
    """No. 4 tests collection for CodeSystem.
    Test File: codesystem-account-billing-status.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-account-billing-status.json"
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
    assert inst.concept[0].code == "parent"
    assert inst.concept[0].display == "Parent"
    assert inst.concept[1].code == "guarantor"
    assert inst.concept[1].display == "Guarantor"
    assert inst.content == "complete"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Relationship between accounts"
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
    assert inst.extension[2].valueInteger == 0
    assert inst.id == "account-relationship"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.2066"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountRelationship"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Account Relationship"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-relationship"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-relationship"
    assert inst.version == "5.0.0"


def test_codesystem_5(base_settings):
    """No. 5 tests collection for CodeSystem.
    Test File: codesystem-account-relationship.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-account-relationship.json"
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
            {"valueDateTime": "2021-01-05T10:01:24+11:00"}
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
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.1.715"
    assert (
        inst.identifier[2].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[2].use == "old"
    assert inst.identifier[2].value == "urn:oid:2.16.840.1.113883.4.642.2.362"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "AccountStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Account Status"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-status"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/account-status"
    assert inst.version == "5.0.0"


def test_codesystem_6(base_settings):
    """No. 6 tests collection for CodeSystem.
    Test File: codesystem-account-status.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-account-status.json"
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.808"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.1.791"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionCardinalityBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Action Cardinality Behavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-cardinality-behavior"
    assert inst.version == "5.0.0"


def test_codesystem_7(base_settings):
    """No. 7 tests collection for CodeSystem.
    Test File: codesystem-action-cardinality-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "codesystem-action-cardinality-behavior.json"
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.1944"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionCode"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Action Code"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-code"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-code"
    assert inst.version == "5.0.0"


def test_codesystem_8(base_settings):
    """No. 8 tests collection for CodeSystem.
    Test File: codesystem-action-code.json
    """
    filename = base_settings["unittest_data_dir"] / "codesystem-action-code.json"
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.816"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.1.799"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionConditionKind"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Action Condition Kind"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-condition-kind"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-condition-kind"
    assert inst.version == "5.0.0"


def test_codesystem_9(base_settings):
    """No. 9 tests collection for CodeSystem.
    Test File: codesystem-action-condition-kind.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-condition-kind.json"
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.4.800"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.1.783"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2023-03-26T15:21:02.749+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareablecodesystem"
    )
    assert inst.name == "ActionGroupingBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Action Grouping Behavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-grouping-behavior"}
        ).valueUri
    )
    assert inst.valueSet == "http://hl7.org/fhir/ValueSet/action-grouping-behavior"
    assert inst.version == "5.0.0"


def test_codesystem_10(base_settings):
    """No. 10 tests collection for CodeSystem.
    Test File: codesystem-action-grouping-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "codesystem-action-grouping-behavior.json"
    )
    inst = codesystem.CodeSystem.model_validate_json(filename.read_bytes())
    assert "CodeSystem" == inst.get_resource_type()

    impl_codesystem_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "CodeSystem" == data["resourceType"]

    inst2 = codesystem.CodeSystem(**data)
    impl_codesystem_10(inst2)
