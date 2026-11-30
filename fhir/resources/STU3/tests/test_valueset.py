# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ValueSet
Release: STU3
Version: 3.0.2
Revision: 11917
Last updated: 2019-10-24T11:53:00+11:00
"""
from .. import valueset
from .conftest import ExternalValidatorModel


def impl_valueset_1(inst):
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/abstract-types"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.22"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "AbstractType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/abstract-types"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_1(base_settings):
    """No. 1 tests collection for ValueSet.
    Test File: valueset-valueset-abstract-types(abstract-types).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-abstract-types(abstract-types).json"
    )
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.714"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "AccountStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-status"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_2(base_settings):
    """No. 2 tests collection for ValueSet.
    Test File: valueset-valueset-account-status(account-status).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-account-status(account-status).json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_2(inst2)


def impl_valueset_3(inst):
    assert inst.compose.include[0].filter[0].op == "is-a"
    assert inst.compose.include[0].filter[0].property == "concept"
    assert inst.compose.include[0].filter[0].value == "_ActAccountCode"
    assert (
        inst.compose.include[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/v3/ActCode"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-24T11:53:00+11:00"}
        ).valueDateTime
    )
    assert inst.description == (
        "This examples value set defines the set of codes that can be"
        " used to represent the type of an account."
    )
    assert inst.experimental is True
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
    assert inst.extension[1].valueInteger == 1
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "pa"
    assert inst.id == "account-type"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.716"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "Account Types"
    assert inst.publisher == "FHIR Project team"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/account-type"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_3(base_settings):
    """No. 3 tests collection for ValueSet.
    Test File: valueset-valueset-account-type(account-type).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-account-type(account-type).json"
    )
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.790"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionCardinalityBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-cardinality-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_4(base_settings):
    """No. 4 tests collection for ValueSet.
    Test File: valueset-valueset-action-cardinality-behavior(action-cardinality-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-cardinality-behavior(action-cardinality-behavior).json"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.798"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionConditionKind"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-condition-kind"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_5(base_settings):
    """No. 5 tests collection for ValueSet.
    Test File: valueset-valueset-action-condition-kind(action-condition-kind).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-condition-kind(action-condition-kind).json"
    )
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
            {"valueUri": "http://hl7.org/fhir/action-grouping-behavior"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.782"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionGroupingBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-grouping-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_6(base_settings):
    """No. 6 tests collection for ValueSet.
    Test File: valueset-valueset-action-grouping-behavior(action-grouping-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-grouping-behavior(action-grouping-behavior).json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_6(inst2)


def impl_valueset_7(inst):
    assert (
        inst.compose.include[0].valueSet[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/practitioner-role"}
        ).valueUri
    )
    assert (
        inst.compose.include[0].valueSet[1]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/relatedperson-relationshiptype"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "other"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-02-15T16:33:00.000-07:00"}
        ).valueDateTime
    )
    assert inst.description == "Either a practitioner role or a relationship type."
    assert inst.experimental is True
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
    assert inst.extension[1].valueInteger == 1
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-wg"
            }
        ).valueUri
    )
    assert inst.extension[2].valueCode == "cds"
    assert inst.id == "action-participant-role"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.779"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2017-04-18T14:44:43.294-07:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionParticipantRole"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-participant-role"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_7(base_settings):
    """No. 7 tests collection for ValueSet.
    Test File: valueset-valueset-action-participant-role(action-participant-role).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-participant-role(action-participant-role).json"
    )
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
            {"valueUri": "http://hl7.org/fhir/action-participant-type"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.794"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionParticipantType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-participant-type"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_8(base_settings):
    """No. 8 tests collection for ValueSet.
    Test File: valueset-valueset-action-participant-type(action-participant-type).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-participant-type(action-participant-type).json"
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
            {"valueUri": "http://hl7.org/fhir/action-precheck-behavior"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.788"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionPrecheckBehavior"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-precheck-behavior"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_9(base_settings):
    """No. 9 tests collection for ValueSet.
    Test File: valueset-valueset-action-precheck-behavior(action-precheck-behavior).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-precheck-behavior(action-precheck-behavior).json"
    )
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
            {"valueUri": "http://hl7.org/fhir/action-relationship-type"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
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
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.3.796"
    assert inst.immutable is True
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2019-10-24T11:53:00+11:00"}
        ).valueInstant
    )
    assert (
        inst.meta.profile[0]
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/shareablevalueset"}
        ).valueUri
    )
    assert inst.name == "ActionRelationshipType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ValueSet/action-relationship-type"}
        ).valueUri
    )
    assert inst.version == "3.0.2"


def test_valueset_10(base_settings):
    """No. 10 tests collection for ValueSet.
    Test File: valueset-valueset-action-relationship-type(action-relationship-type).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "valueset-valueset-action-relationship-type(action-relationship-type).json"
    )
    inst = valueset.ValueSet.model_validate_json(filename.read_bytes())
    assert "ValueSet" == inst.get_resource_type()

    impl_valueset_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ValueSet" == data["resourceType"]

    inst2 = valueset.ValueSet(**data)
    impl_valueset_10(inst2)
