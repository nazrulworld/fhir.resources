# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ValueSet
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import valueset
from .conftest import ExternalValidatorModel


def impl_valueset_1(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/FHIR-version"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.1309"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "FHIRVersion"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "active"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-FHIR-'
        'version.html"><code>http://hl7.org/fhir/FHIR-'
        "version</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "FHIRVersion"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/FHIR-version"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_1(base_settings):
    """No. 1 tests collection for ValueSet.
    Test File: valueset-FHIR-version.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-FHIR-version.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_1(inst2)


def impl_valueset_2(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-aggregate"}
        ).valueUri
    )
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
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
    assert inst.extension[2].valueInteger == 2
    assert inst.id == "account-aggregate"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.3227"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountAggregate"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-account-'
        'aggregate.html"><code>http://hl7.org/fhir/account-'
        "aggregate</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "Account Aggregate"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-aggregate"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_2(base_settings):
    """No. 2 tests collection for ValueSet.
    Test File: valueset-account-aggregate.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-account-aggregate.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_2(inst2)


def impl_valueset_3(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-balance-term"}
        ).valueUri
    )
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Indicates the account balance's age."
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
    assert inst.id == "account-balance-term"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.3226"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountBalanceTerm"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-account-balance-'
        'term.html"><code>http://hl7.org/fhir/account-balance-'
        "term</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "Account Balance Term"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-balance-term"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_3(base_settings):
    """No. 3 tests collection for ValueSet.
    Test File: valueset-account-balance-term.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-account-balance-term.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_3(inst2)


def impl_valueset_4(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-billing-status"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
    assert inst.extension[2].valueInteger == 2
    assert inst.id == "account-billing-status"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.3224"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountBillingStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Example Account Billing Statuses"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-billing-status"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_4(base_settings):
    """No. 4 tests collection for ValueSet.
    Test File: valueset-account-billing-status.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "valueset-account-billing-status.json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_4(inst2)


def impl_valueset_5(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-relationship"}
        ).valueUri
    )
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Relationship between accounts"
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
    assert inst.extension[2].valueInteger == 1
    assert inst.id == "account-relationship"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.3225"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountRelationship"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-account-'
        'relationship.html"><code>http://hl7.org/fhir/account-'
        "relationship</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "Account Relationship"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-relationship"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_5(base_settings):
    """No. 5 tests collection for ValueSet.
    Test File: valueset-account-relationship.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-account-relationship.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_5(inst2)


def impl_valueset_6(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/account-status"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.726"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.3.714"
    assert (
        inst.identifier[2].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[2].use == "old"
    assert inst.identifier[2].value == "urn:oid:2.16.840.1.113883.4.642.2.362"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-account-'
        'status.html"><code>http://hl7.org/fhir/account-'
        "status</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "Account Status"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-status"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_6(base_settings):
    """No. 6 tests collection for ValueSet.
    Test File: valueset-account-status.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-account-status.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_6(inst2)


def impl_valueset_7(inst):
    assert inst.compose.include[0].filter[0].op == "is-a"
    assert inst.compose.include[0].filter[0].property == "concept"
    assert inst.compose.include[0].filter[0].value == "_ActAccountCode"
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.description == (
        "This examples value set defines the set of codes that can be"
        " used to represent the type of an account."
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
    assert inst.id == "account-type"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.728"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.3.716"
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "AccountTypes"
    assert inst.publisher == "FHIR Project team"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Account Types"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-type"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_7(base_settings):
    """No. 7 tests collection for ValueSet.
    Test File: valueset-account-type.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-account-type.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_7(inst2)


def impl_valueset_8(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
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
    assert inst.extension[2].valueInteger == 4
    assert inst.id == "action-cardinality-behavior"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.807"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.3.790"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "ActionCardinalityBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Action Cardinality Behavior"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_8(base_settings):
    """No. 8 tests collection for ValueSet.
    Test File: valueset-action-cardinality-behavior.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "valueset-action-cardinality-behavior.json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_8(inst2)


def impl_valueset_9(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-code"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert inst.description == "Provides examples of actions to be performed."
    assert inst.experimental is True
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
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.3051"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "ActionCode"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><ul><li>Include '
        'all codes defined in <a href="codesystem-action-'
        'code.html"><code>http://hl7.org/fhir/action-'
        "code</code></a></li></ul></div>"
    )
    assert inst.text.status == "generated"
    assert inst.title == "Action Code"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-code"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_9(base_settings):
    """No. 9 tests collection for ValueSet.
    Test File: valueset-action-code.json
    """
    filename = base_settings["unittest_data_dir"] / "valueset-action-code.json"
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_9(inst2)


def impl_valueset_10(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/action-condition-kind"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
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
    assert inst.extension[2].valueInteger == 4
    assert inst.id == "action-condition-kind"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.815"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[1].use == "old"
    assert inst.identifier[1].value == "urn:oid:2.16.840.1.113883.4.642.3.798"
    assert inst.immutable is True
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
        == "http://hl7.org/fhir/StructureDefinition/shareablevalueset"
    )
    assert inst.name == "ActionConditionKind"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Action Condition Kind"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-condition-kind"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_valueset_10(base_settings):
    """No. 10 tests collection for ValueSet.
    Test File: valueset-action-condition-kind.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "valueset-action-condition-kind.json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_10(inst2)
