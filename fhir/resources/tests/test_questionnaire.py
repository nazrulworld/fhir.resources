# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Questionnaire
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import questionnaire
from .conftest import ExternalValidatorModel


def impl_questionnaire_1(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-Account1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "Account-flyover"
    assert inst.item[0].item[0].text == (
        "A financial tool for tracking value accrued for a particular"
        " purpose.  In the healthcare field, used to track charges "
        "for a patient, cost centers, etc."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "Account.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "Account.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "Account.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "Account.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "Account.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[3].item[0].linkId == "Account.implicitRules-flyover"
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].item[1].linkId == "Account.implicitRules.value"
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "Account.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "Account.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "Account.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "Account.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "Account.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "Account.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "Account.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "Account.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "Account.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "Account.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[8].item[0].linkId == "Account.modifierExtension-flyover"
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "Account.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "Account.identifier-flyover"
    assert inst.item[0].item[9].item[0].text == (
        "Unique identifier used to reference the account.  Might or "
        "might not be intended for human use (e.g. credit card "
        "number)."
    )
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "Account.identifier.label"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].item[2].linkId == "Account.identifier.system"
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert inst.item[0].item[9].item[3].linkId == "Account.identifier.value"
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "Account.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "Account number"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "Account"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == "Tracks balance, charges, for patient or cost center"
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (Patient Administration)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-Account1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_1(base_settings):
    """No. 1 tests collection for Questionnaire.
    Test File: account-questionnaire.json
    """
    filename = base_settings["unittest_data_dir"] / "account-questionnaire.json"
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_1(inst2)


def impl_questionnaire_2(inst):
    assert inst.contained[0].id == "vs2"
    assert inst.contained[1].id == "vs3"
    assert inst.contained[2].id == "vs4"
    assert inst.contained[3].id == "vs5"
    assert inst.contained[4].id == "vs6"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-ActivityDefinition1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "ActivityDefinition-flyover"
    assert inst.item[0].item[0].text == (
        "This resource allows for the definition of some activity to "
        "be performed, independent of a particular patient, "
        "practitioner, or other performance context."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "ActivityDefinition.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "ActivityDefinition.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "ActivityDefinition.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "ActivityDefinition.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "ActivityDefinition.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].linkId
        == "ActivityDefinition.implicitRules-flyover"
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert (
        inst.item[0].item[3].item[1].linkId == "ActivityDefinition.implicitRules.value"
    )
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "ActivityDefinition.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "ActivityDefinition.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "ActivityDefinition.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "ActivityDefinition.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "ActivityDefinition.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "ActivityDefinition.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "ActivityDefinition.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "ActivityDefinition.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "ActivityDefinition.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "ActivityDefinition.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId
        == "ActivityDefinition.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "ActivityDefinition.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[9].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "ActivityDefinition.url-flyover"
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "ActivityDefinition.url.value"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == (
        "Canonical identifier for this activity definition, "
        "represented as a URI (globally unique)"
    )
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].linkId == "ActivityDefinition.url"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "ActivityDefinition"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "The definition of a specific activity to be taken, "
        "independent of any particular patient or context"
    )
    assert inst.item[0].type == "group"
    assert (
        inst.publisher == "Health Level Seven International (Clinical Decision Support)"
    )
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-ActivityDefinition1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_2(base_settings):
    """No. 2 tests collection for Questionnaire.
    Test File: activitydefinition-questionnaire.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "activitydefinition-questionnaire.json"
    )
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_2(inst2)


def impl_questionnaire_3(inst):
    assert inst.contained[0].id == "vs2"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-ActorDefinition1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "ActorDefinition-flyover"
    assert inst.item[0].item[0].text == (
        "Describes an actor - a human or an application that plays a "
        "role in data exchange, and that may have obligations "
        "associated with the role the actor plays."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "ActorDefinition.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "ActorDefinition.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "ActorDefinition.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "ActorDefinition.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "ActorDefinition.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].linkId == "ActorDefinition.implicitRules-flyover"
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].item[1].linkId == "ActorDefinition.implicitRules.value"
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "ActorDefinition.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "ActorDefinition.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "ActorDefinition.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "ActorDefinition.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "ActorDefinition.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "ActorDefinition.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "ActorDefinition.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "ActorDefinition.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "ActorDefinition.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "ActorDefinition.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId
        == "ActorDefinition.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "ActorDefinition.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[9].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "ActorDefinition.url-flyover"
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "ActorDefinition.url.value"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == (
        "Canonical identifier for this actor definition, represented "
        "as a URI (globally unique)"
    )
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].linkId == "ActorDefinition.url"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "ActorDefinition"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == "An application that exchanges data"
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (FHIR Infrastructure)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-ActorDefinition1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_3(base_settings):
    """No. 3 tests collection for Questionnaire.
    Test File: actordefinition-questionnaire.json
    """
    filename = base_settings["unittest_data_dir"] / "actordefinition-questionnaire.json"
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_3(inst2)


def impl_questionnaire_4(inst):
    assert inst.contained[0].id == "vs2"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-28T16:55:11+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-actualgroup1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-minOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].extension[0].valueInteger == 1
    assert (
        inst.item[0].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].extension[1].valueInteger == 1
    assert inst.item[0].item[0].linkId == "Group-display"
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].linkId == "Group-flyover"
    assert inst.item[0].item[1].type == "display"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[1].valueString == "string"
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "Group.id-flyover"
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].item[1].linkId == "Group.id.value"
    assert inst.item[0].item[2].item[1].repeats is False
    assert inst.item[0].item[2].item[1].required is False
    assert inst.item[0].item[2].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[2].item[1].type == "string"
    assert inst.item[0].item[2].linkId == "Group.id"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[3].item[0].linkId == "Group.meta-flyover"
    assert inst.item[0].item[3].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].linkId == "Group.meta"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].text == "Metadata about the resource"
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "Group.implicitRules-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].linkId == "Group.implicitRules.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert (
        inst.item[0].item[4].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[4].item[1].type == "string"
    assert inst.item[0].item[4].linkId == "Group.implicitRules"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[1].valueString == "code"
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "Group.language-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[5].item[1].linkId == "Group.language.value"
    assert inst.item[0].item[5].item[1].repeats is False
    assert inst.item[0].item[5].item[1].required is False
    assert inst.item[0].item[5].item[1].text == "language"
    assert inst.item[0].item[5].item[1].type == "coding"
    assert inst.item[0].item[5].linkId == "Group.language"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[6].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "Group.text-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "Group.text"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert (
        inst.item[0].item[6].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "Group.contained-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "Group.contained"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Contained, inline Resources"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[8].item[0].linkId == "Group.extension-flyover"
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "Group.extension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Additional content defined by implementations"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "Group.modifierExtension-flyover"
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].linkId == "Group.modifierExtension"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "Group"
    assert inst.item[0].repeats is False
    assert inst.item[0].required is True
    assert inst.item[0].text == "Group of multiple entities"
    assert inst.item[0].type == "group"
    assert inst.publisher == "HL7"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-actualgroup1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_4(base_settings):
    """No. 4 tests collection for Questionnaire.
    Test File: actualgroup-questionnaire.json
    """
    filename = base_settings["unittest_data_dir"] / "actualgroup-questionnaire.json"
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_4(inst2)


def impl_questionnaire_5(inst):
    assert inst.contained[0].id == "vs2"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-AdministrableProductDefinition1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "AdministrableProductDefinition-flyover"
    assert inst.item[0].item[0].text == (
        "A medicinal product in the final form which is suitable for "
        "administering to a patient (after any mixing of multiple "
        "components, dissolution etc. has been performed)."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].linkId
        == "AdministrableProductDefinition.id-flyover"
    )
    assert inst.item[0].item[1].item[0].type == "display"
    assert (
        inst.item[0].item[1].item[1].linkId == "AdministrableProductDefinition.id.value"
    )
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "AdministrableProductDefinition.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].linkId
        == "AdministrableProductDefinition.meta-flyover"
    )
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "AdministrableProductDefinition.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].linkId
        == "AdministrableProductDefinition.implicitRules-flyover"
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert (
        inst.item[0].item[3].item[1].linkId
        == "AdministrableProductDefinition.implicitRules.value"
    )
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "AdministrableProductDefinition.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].linkId
        == "AdministrableProductDefinition.language-flyover"
    )
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert (
        inst.item[0].item[4].item[1].linkId
        == "AdministrableProductDefinition.language.value"
    )
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "AdministrableProductDefinition.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].linkId
        == "AdministrableProductDefinition.text-flyover"
    )
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "AdministrableProductDefinition.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].linkId
        == "AdministrableProductDefinition.contained-flyover"
    )
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "AdministrableProductDefinition.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].linkId
        == "AdministrableProductDefinition.extension-flyover"
    )
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "AdministrableProductDefinition.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId
        == "AdministrableProductDefinition.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert (
        inst.item[0].item[8].linkId
        == "AdministrableProductDefinition.modifierExtension"
    )
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].linkId
        == "AdministrableProductDefinition.identifier-flyover"
    )
    assert (
        inst.item[0].item[9].item[0].text
        == "An identifier for the administrable product."
    )
    assert inst.item[0].item[9].item[0].type == "display"
    assert (
        inst.item[0].item[9].item[1].linkId
        == "AdministrableProductDefinition.identifier.label"
    )
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert (
        inst.item[0].item[9].item[2].linkId
        == "AdministrableProductDefinition.identifier.system"
    )
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert (
        inst.item[0].item[9].item[3].linkId
        == "AdministrableProductDefinition.identifier.value"
    )
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "AdministrableProductDefinition.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "An identifier for the administrable product"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "AdministrableProductDefinition"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "A medicinal product in the final form, suitable for "
        "administration - after any mixing of multiple components"
    )
    assert inst.item[0].type == "group"
    assert inst.publisher == (
        "Health Level Seven International (Biomedical Research and " "Regulation)"
    )
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/Questionnaire/qgen-AdministrableProductDefinition1"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_5(base_settings):
    """No. 5 tests collection for Questionnaire.
    Test File: administrableproductdefinition-questionnaire.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "administrableproductdefinition-questionnaire.json"
    )
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_5(inst2)


def impl_questionnaire_6(inst):
    assert inst.contained[0].id == "vs2"
    assert inst.contained[1].id == "vs3"
    assert inst.contained[2].id == "vs4"
    assert inst.contained[3].id == "vs5"
    assert inst.contained[4].id == "vs6"
    assert inst.contained[5].id == "vs7"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-AdverseEvent1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "AdverseEvent-flyover"
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "AdverseEvent.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "AdverseEvent.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "AdverseEvent.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "AdverseEvent.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "AdverseEvent.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[3].item[0].linkId == "AdverseEvent.implicitRules-flyover"
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].item[1].linkId == "AdverseEvent.implicitRules.value"
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "AdverseEvent.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "AdverseEvent.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "AdverseEvent.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "AdverseEvent.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "AdverseEvent.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "AdverseEvent.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "AdverseEvent.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "AdverseEvent.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "AdverseEvent.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "AdverseEvent.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId == "AdverseEvent.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "AdverseEvent.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "AdverseEvent.identifier-flyover"
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "AdverseEvent.identifier.label"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].item[2].linkId == "AdverseEvent.identifier.system"
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert inst.item[0].item[9].item[3].linkId == "AdverseEvent.identifier.value"
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "AdverseEvent.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "Business identifier for the event"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "AdverseEvent"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "An event that may be related to unintended effects on a "
        "patient or research participant"
    )
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (Patient Care)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-AdverseEvent1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_6(base_settings):
    """No. 6 tests collection for Questionnaire.
    Test File: adverseevent-questionnaire.json
    """
    filename = base_settings["unittest_data_dir"] / "adverseevent-questionnaire.json"
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_6(inst2)


def impl_questionnaire_7(inst):
    assert inst.contained[0].id == "vs2"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-AllergyIntolerance1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "AllergyIntolerance-display"
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].linkId == "AllergyIntolerance-flyover"
    assert inst.item[0].item[1].text == (
        "Risk of harmful or undesirable physiological response which "
        "is specific to an individual and associated with exposure to"
        " a substance."
    )
    assert inst.item[0].item[1].type == "display"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[1].valueString == "string"
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "AllergyIntolerance.id-flyover"
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].item[1].linkId == "AllergyIntolerance.id.value"
    assert inst.item[0].item[2].item[1].repeats is False
    assert inst.item[0].item[2].item[1].required is False
    assert inst.item[0].item[2].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[2].item[1].type == "string"
    assert inst.item[0].item[2].linkId == "AllergyIntolerance.id"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[3].item[0].linkId == "AllergyIntolerance.meta-flyover"
    assert inst.item[0].item[3].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].linkId == "AllergyIntolerance.meta"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].text == "Metadata about the resource"
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].linkId
        == "AllergyIntolerance.implicitRules-flyover"
    )
    assert inst.item[0].item[4].item[0].type == "display"
    assert (
        inst.item[0].item[4].item[1].linkId == "AllergyIntolerance.implicitRules.value"
    )
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert (
        inst.item[0].item[4].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[4].item[1].type == "string"
    assert inst.item[0].item[4].linkId == "AllergyIntolerance.implicitRules"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[1].valueString == "code"
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "AllergyIntolerance.language-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[5].item[1].linkId == "AllergyIntolerance.language.value"
    assert inst.item[0].item[5].item[1].repeats is False
    assert inst.item[0].item[5].item[1].required is False
    assert inst.item[0].item[5].item[1].text == "language"
    assert inst.item[0].item[5].item[1].type == "coding"
    assert inst.item[0].item[5].linkId == "AllergyIntolerance.language"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[6].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "AllergyIntolerance.text-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "AllergyIntolerance.text"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert (
        inst.item[0].item[6].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "AllergyIntolerance.contained-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "AllergyIntolerance.contained"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Contained, inline Resources"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[8].item[0].linkId == "AllergyIntolerance.extension-flyover"
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "AllergyIntolerance.extension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Additional content defined by implementations"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].linkId
        == "AllergyIntolerance.modifierExtension-flyover"
    )
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].linkId == "AllergyIntolerance.modifierExtension"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "AllergyIntolerance"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "Allergy or Intolerance (generally: Risk of adverse reaction " "to a substance)"
    )
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (Patient Care)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-AllergyIntolerance1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_7(base_settings):
    """No. 7 tests collection for Questionnaire.
    Test File: allergyintolerance-questionnaire.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "allergyintolerance-questionnaire.json"
    )
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_7(inst2)


def impl_questionnaire_8(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-Appointment1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "Appointment-flyover"
    assert inst.item[0].item[0].text == (
        "A booking of a healthcare event among patient(s), "
        "practitioner(s), related person(s) and/or device(s) for a "
        "specific date/time. This may result in one or more "
        "Encounter(s)."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "Appointment.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "Appointment.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "Appointment.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "Appointment.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "Appointment.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[3].item[0].linkId == "Appointment.implicitRules-flyover"
    assert inst.item[0].item[3].item[0].type == "display"
    assert inst.item[0].item[3].item[1].linkId == "Appointment.implicitRules.value"
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "Appointment.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "Appointment.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "Appointment.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "Appointment.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "Appointment.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "Appointment.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "Appointment.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "Appointment.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "Appointment.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "Appointment.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId == "Appointment.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "Appointment.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[9].item[0].linkId == "Appointment.identifier-flyover"
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "Appointment.identifier.label"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].item[2].linkId == "Appointment.identifier.system"
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert inst.item[0].item[9].item[3].linkId == "Appointment.identifier.value"
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "Appointment.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "External Ids for this item"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "Appointment"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "A booking of a healthcare event among patient(s), "
        "practitioner(s), related person(s) and/or device(s) for a "
        "specific date/time. This may result in one or more "
        "Encounter(s)"
    )
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (Patient Administration)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-Appointment1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_8(base_settings):
    """No. 8 tests collection for Questionnaire.
    Test File: appointment-questionnaire.json
    """
    filename = base_settings["unittest_data_dir"] / "appointment-questionnaire.json"
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_8(inst2)


def impl_questionnaire_9(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-AppointmentResponse1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "AppointmentResponse-flyover"
    assert inst.item[0].item[0].text == (
        "A reply to an appointment request for a patient and/or "
        "practitioner(s), such as a confirmation or rejection."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "AppointmentResponse.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "AppointmentResponse.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "AppointmentResponse.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "AppointmentResponse.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "AppointmentResponse.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].linkId
        == "AppointmentResponse.implicitRules-flyover"
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert (
        inst.item[0].item[3].item[1].linkId == "AppointmentResponse.implicitRules.value"
    )
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "AppointmentResponse.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "AppointmentResponse.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "AppointmentResponse.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "AppointmentResponse.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "AppointmentResponse.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "AppointmentResponse.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].linkId == "AppointmentResponse.contained-flyover"
    )
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "AppointmentResponse.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].linkId == "AppointmentResponse.extension-flyover"
    )
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "AppointmentResponse.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId
        == "AppointmentResponse.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "AppointmentResponse.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].linkId == "AppointmentResponse.identifier-flyover"
    )
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "AppointmentResponse.identifier.label"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert (
        inst.item[0].item[9].item[2].linkId == "AppointmentResponse.identifier.system"
    )
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert inst.item[0].item[9].item[3].linkId == "AppointmentResponse.identifier.value"
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "AppointmentResponse.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert inst.item[0].item[9].text == "External Ids for this item"
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "AppointmentResponse"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "A reply to an appointment request for a patient and/or "
        "practitioner(s), such as a confirmation or rejection"
    )
    assert inst.item[0].type == "group"
    assert inst.publisher == "Health Level Seven International (Patient Administration)"
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-AppointmentResponse1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_9(base_settings):
    """No. 9 tests collection for Questionnaire.
    Test File: appointmentresponse-questionnaire.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "appointmentresponse-questionnaire.json"
    )
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_9(inst2)


def impl_questionnaire_10(inst):
    assert inst.contained[0].id == "vs2"
    assert inst.contained[1].id == "vs3"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "qgen-ArtifactAssessment1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[0].linkId == "ArtifactAssessment-flyover"
    assert inst.item[0].item[0].text == (
        "This Resource provides one or more comments, classifiers or "
        "ratings about a Resource and supports attribution and rights"
        " management metadata for the added content."
    )
    assert inst.item[0].item[0].type == "display"
    assert (
        inst.item[0].item[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[1].extension[1].valueString == "string"
    assert (
        inst.item[0].item[1].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[1].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[1].item[0].linkId == "ArtifactAssessment.id-flyover"
    assert inst.item[0].item[1].item[0].type == "display"
    assert inst.item[0].item[1].item[1].linkId == "ArtifactAssessment.id.value"
    assert inst.item[0].item[1].item[1].repeats is False
    assert inst.item[0].item[1].item[1].required is False
    assert inst.item[0].item[1].item[1].text == "Logical id of this artifact"
    assert inst.item[0].item[1].item[1].type == "string"
    assert inst.item[0].item[1].linkId == "ArtifactAssessment.id"
    assert inst.item[0].item[1].repeats is True
    assert inst.item[0].item[1].required is False
    assert inst.item[0].item[1].type == "group"
    assert (
        inst.item[0].item[2].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[2].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[2].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[2].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[2].item[0].linkId == "ArtifactAssessment.meta-flyover"
    assert inst.item[0].item[2].item[0].text == (
        "The metadata about the resource. This is content that is "
        "maintained by the infrastructure. Changes to the content "
        "might not always be associated with version changes to the "
        "resource."
    )
    assert inst.item[0].item[2].item[0].type == "display"
    assert inst.item[0].item[2].linkId == "ArtifactAssessment.meta"
    assert inst.item[0].item[2].repeats is True
    assert inst.item[0].item[2].required is False
    assert inst.item[0].item[2].text == "Metadata about the resource"
    assert inst.item[0].item[2].type == "group"
    assert (
        inst.item[0].item[3].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[3].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[3].extension[1].valueString == "uri"
    assert (
        inst.item[0].item[3].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[3].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[3].item[0].linkId
        == "ArtifactAssessment.implicitRules-flyover"
    )
    assert inst.item[0].item[3].item[0].type == "display"
    assert (
        inst.item[0].item[3].item[1].linkId == "ArtifactAssessment.implicitRules.value"
    )
    assert inst.item[0].item[3].item[1].repeats is False
    assert inst.item[0].item[3].item[1].required is False
    assert (
        inst.item[0].item[3].item[1].text
        == "A set of rules under which this content was created"
    )
    assert inst.item[0].item[3].item[1].type == "string"
    assert inst.item[0].item[3].linkId == "ArtifactAssessment.implicitRules"
    assert inst.item[0].item[3].repeats is True
    assert inst.item[0].item[3].required is False
    assert inst.item[0].item[3].type == "group"
    assert (
        inst.item[0].item[4].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[4].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[4].extension[1].valueString == "code"
    assert (
        inst.item[0].item[4].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[4].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[4].item[0].linkId == "ArtifactAssessment.language-flyover"
    assert inst.item[0].item[4].item[0].type == "display"
    assert inst.item[0].item[4].item[1].answerConstraint == "optionsOrType"
    assert inst.item[0].item[4].item[1].linkId == "ArtifactAssessment.language.value"
    assert inst.item[0].item[4].item[1].repeats is False
    assert inst.item[0].item[4].item[1].required is False
    assert inst.item[0].item[4].item[1].text == "language"
    assert inst.item[0].item[4].item[1].type == "coding"
    assert inst.item[0].item[4].linkId == "ArtifactAssessment.language"
    assert inst.item[0].item[4].repeats is True
    assert inst.item[0].item[4].required is False
    assert inst.item[0].item[4].type == "group"
    assert (
        inst.item[0].item[5].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-maxOccurs"
            }
        ).valueUri
    )
    assert inst.item[0].item[5].extension[0].valueInteger == 1
    assert (
        inst.item[0].item[5].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[5].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[5].item[0].linkId == "ArtifactAssessment.text-flyover"
    assert inst.item[0].item[5].item[0].type == "display"
    assert inst.item[0].item[5].linkId == "ArtifactAssessment.text"
    assert inst.item[0].item[5].repeats is True
    assert inst.item[0].item[5].required is False
    assert (
        inst.item[0].item[5].text
        == "Text summary of the resource, for human interpretation"
    )
    assert inst.item[0].item[5].type == "group"
    assert (
        inst.item[0].item[6].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[6].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[6].item[0].linkId == "ArtifactAssessment.contained-flyover"
    assert inst.item[0].item[6].item[0].type == "display"
    assert inst.item[0].item[6].linkId == "ArtifactAssessment.contained"
    assert inst.item[0].item[6].repeats is True
    assert inst.item[0].item[6].required is False
    assert inst.item[0].item[6].text == "Contained, inline Resources"
    assert inst.item[0].item[6].type == "group"
    assert (
        inst.item[0].item[7].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[7].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert inst.item[0].item[7].item[0].linkId == "ArtifactAssessment.extension-flyover"
    assert inst.item[0].item[7].item[0].type == "display"
    assert inst.item[0].item[7].linkId == "ArtifactAssessment.extension"
    assert inst.item[0].item[7].repeats is True
    assert inst.item[0].item[7].required is False
    assert inst.item[0].item[7].text == "Additional content defined by implementations"
    assert inst.item[0].item[7].type == "group"
    assert (
        inst.item[0].item[8].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[8].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[8].item[0].linkId
        == "ArtifactAssessment.modifierExtension-flyover"
    )
    assert inst.item[0].item[8].item[0].type == "display"
    assert inst.item[0].item[8].linkId == "ArtifactAssessment.modifierExtension"
    assert inst.item[0].item[8].repeats is True
    assert inst.item[0].item[8].required is False
    assert inst.item[0].item[8].text == "Extensions that cannot be ignored"
    assert inst.item[0].item[8].type == "group"
    assert (
        inst.item[0].item[9].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-fhirType"
            }
        ).valueUri
    )
    assert inst.item[0].item[9].extension[0].valueString == "Identifier"
    assert (
        inst.item[0].item[9].item[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/questionnaire-itemControl"
            }
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].code
        == "flyover"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].display
        == "Fly-over"
    )
    assert (
        inst.item[0].item[9].item[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/questionnaire-item-control"}
        ).valueUri
    )
    assert (
        inst.item[0].item[9].item[0].linkId == "ArtifactAssessment.identifier-flyover"
    )
    assert inst.item[0].item[9].item[0].type == "display"
    assert inst.item[0].item[9].item[1].linkId == "ArtifactAssessment.identifier.label"
    assert inst.item[0].item[9].item[1].repeats is False
    assert inst.item[0].item[9].item[1].required is False
    assert inst.item[0].item[9].item[1].text == "label:"
    assert inst.item[0].item[9].item[1].type == "string"
    assert inst.item[0].item[9].item[2].linkId == "ArtifactAssessment.identifier.system"
    assert inst.item[0].item[9].item[2].repeats is False
    assert inst.item[0].item[9].item[2].required is False
    assert inst.item[0].item[9].item[2].text == "system:"
    assert inst.item[0].item[9].item[2].type == "string"
    assert inst.item[0].item[9].item[3].linkId == "ArtifactAssessment.identifier.value"
    assert inst.item[0].item[9].item[3].repeats is False
    assert inst.item[0].item[9].item[3].required is False
    assert inst.item[0].item[9].item[3].text == "value:"
    assert inst.item[0].item[9].item[3].type == "string"
    assert inst.item[0].item[9].linkId == "ArtifactAssessment.identifier"
    assert inst.item[0].item[9].repeats is True
    assert inst.item[0].item[9].required is False
    assert (
        inst.item[0].item[9].text == "Additional identifier for the artifact assessment"
    )
    assert inst.item[0].item[9].type == "group"
    assert inst.item[0].linkId == "ArtifactAssessment"
    assert inst.item[0].repeats is True
    assert inst.item[0].required is False
    assert inst.item[0].text == (
        "Adds metadata-supported comments, classifiers or ratings "
        "related to a Resource"
    )
    assert inst.item[0].type == "group"
    assert (
        inst.publisher == "Health Level Seven International (Clinical Decision Support)"
    )
    assert inst.status == "draft"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Questionnaire/qgen-ArtifactAssessment1"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_questionnaire_10(base_settings):
    """No. 10 tests collection for Questionnaire.
    Test File: artifactassessment-questionnaire.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "artifactassessment-questionnaire.json"
    )
    inst = questionnaire.Questionnaire.model_validate_json(filename.read_bytes())
    assert "Questionnaire" == inst.get_resource_type()

    impl_questionnaire_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Questionnaire" == data["resourceType"]

    inst2 = questionnaire.Questionnaire(**data)
    impl_questionnaire_10(inst2)
