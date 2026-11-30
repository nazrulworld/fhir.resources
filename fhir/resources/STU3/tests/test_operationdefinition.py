# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/OperationDefinition
Release: STU3
Version: 3.0.2
Revision: 11917
Last updated: 2019-10-24T11:53:00+11:00
"""
from .. import operationdefinition
from .conftest import ExternalValidatorModel


def impl_operationdefinition_1(inst):
    assert inst.code == "apply"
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
        "The apply operation realizes a definition in a specific " "context"
    )
    assert inst.id == "ActivityDefinition-apply"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Apply"
    assert (
        inst.parameter[0].documentation
        == "The patient that is the target of the activity to be applied"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "patient"
    assert (
        inst.parameter[0].profile.reference
        == "http://hl7.org/fhir/StructureDefinition/Patient"
    )
    assert inst.parameter[0].type == "Reference"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == "The encounter in context, if any"
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "encounter"
    assert (
        inst.parameter[1].profile.reference
        == "http://hl7.org/fhir/StructureDefinition/Encounter"
    )
    assert inst.parameter[1].type == "Reference"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == "The practitioner in context"
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "practitioner"
    assert (
        inst.parameter[2].profile.reference
        == "http://hl7.org/fhir/StructureDefinition/Practitioner"
    )
    assert inst.parameter[2].type == "Reference"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == "The organization in context"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 0
    assert inst.parameter[3].name == "organization"
    assert (
        inst.parameter[3].profile.reference
        == "http://hl7.org/fhir/StructureDefinition/Organization"
    )
    assert inst.parameter[3].type == "Reference"
    assert inst.parameter[3].use == "in"
    assert inst.parameter[4].documentation == (
        "The type of user initiating the request, e.g. patient, "
        "healthcare provider, or specific type of healthcare provider"
        " (physician, nurse, etc.)"
    )
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "userType"
    assert inst.parameter[4].type == "CodeableConcept"
    assert inst.parameter[4].use == "in"
    assert (
        inst.parameter[5].documentation
        == "Preferred language of the person using the system"
    )
    assert inst.parameter[5].max == "1"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "userLanguage"
    assert inst.parameter[5].type == "CodeableConcept"
    assert inst.parameter[5].use == "in"
    assert inst.parameter[6].max == "1"
    assert inst.parameter[6].min == 0
    assert inst.parameter[6].name == "userTaskContext"
    assert inst.parameter[6].type == "CodeableConcept"
    assert inst.parameter[6].use == "in"
    assert inst.parameter[7].documentation == (
        "The current setting of the request (inpatient, outpatient, " "etc)"
    )
    assert inst.parameter[7].max == "1"
    assert inst.parameter[7].min == 0
    assert inst.parameter[7].name == "setting"
    assert inst.parameter[7].type == "CodeableConcept"
    assert inst.parameter[7].use == "in"
    assert (
        inst.parameter[8].documentation
        == "Additional detail about the setting of the request, if any"
    )
    assert inst.parameter[8].max == "1"
    assert inst.parameter[8].min == 0
    assert inst.parameter[8].name == "settingContext"
    assert inst.parameter[8].type == "CodeableConcept"
    assert inst.parameter[8].use == "in"
    assert (
        inst.parameter[9].documentation
        == "The resource that is the result of applying the definition"
    )
    assert inst.parameter[9].max == "1"
    assert inst.parameter[9].min == 1
    assert inst.parameter[9].name == "return"
    assert inst.parameter[9].type == "Any"
    assert inst.parameter[9].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "ActivityDefinition"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/ActivityDefinition-apply"
            }
        ).valueUri
    )


def test_operationdefinition_1(base_settings):
    """No. 1 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-activitydefinition-apply(ActivityDefinition-apply).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-activitydefinition-apply(ActivityDefinition-apply).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_1(inst2)


def impl_operationdefinition_2(inst):
    assert inst.code == "data-requirements"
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
        "The data-requirements operation aggregates and returns the "
        "parameters and data requirements for the activity definition"
        " and all its dependencies as a single module definition "
        "library"
    )
    assert inst.id == "ActivityDefinition-data-requirements"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Data Requirements"
    assert inst.parameter[0].documentation == (
        "The result of the requirements gathering represented as a "
        "module-definition Library that describes the aggregate "
        "parameters, data requirements, and dependencies of the "
        "activity definition"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "return"
    assert inst.parameter[0].type == "Library"
    assert inst.parameter[0].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "ActivityDefinition"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/ActivityDefinition-data-requirements"
            }
        ).valueUri
    )


def test_operationdefinition_2(base_settings):
    """No. 2 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-activitydefinition-data-requirements(ActivityDefinition-data-requirements).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-activitydefinition-data-requirements(ActivityDefinition-data-requirements).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_2(inst2)


def impl_operationdefinition_3(inst):
    assert inst.code == "conforms"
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
    assert inst.id == "CapabilityStatement-conforms"
    assert inst.instance is False
    assert inst.kind == "operation"
    assert inst.name == "Test if a server implements a client's required operations"
    assert inst.parameter[0].documentation == (
        "The canonical URL for the left-hand system's capability " "statement"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "left"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "The canonical URL for the right-hand system's capability " "statement"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "right"
    assert inst.parameter[1].type == "uri"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "What kind of comparison to perform - server to server, or "
        "client to server (use the codes 'server/server' or "
        "'client/server')"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "mode"
    assert inst.parameter[2].type == "code"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == "Outcome of the CapabilityStatement test"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 1
    assert inst.parameter[3].name == "issues"
    assert inst.parameter[3].type == "OperationOutcome"
    assert inst.parameter[3].use == "out"
    assert inst.parameter[4].documentation == (
        "The intersection of the functionality described by the "
        "CapabilityStatement resources"
    )
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "union"
    assert inst.parameter[4].type == "CapabilityStatement"
    assert inst.parameter[4].use == "out"
    assert inst.parameter[5].documentation == (
        "The union of the functionality described by the "
        "CapabilityStatement resources"
    )
    assert inst.parameter[5].max == "1"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "intersection"
    assert inst.parameter[5].type == "CapabilityStatement"
    assert inst.parameter[5].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CapabilityStatement"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-conforms"
            }
        ).valueUri
    )


def test_operationdefinition_3(base_settings):
    """No. 3 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-capabilitystatement-conforms(CapabilityStatement-conforms).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-capabilitystatement-conforms(CapabilityStatement-conforms).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_3(inst2)


def impl_operationdefinition_4(inst):
    assert inst.code == "implements"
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
    assert inst.id == "CapabilityStatement-implements"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Test if a server implements a client's required operations"
    assert inst.parameter[0].documentation == (
        "The canonical URL for the server capability statement - use "
        "this if the implements is not invoked on an instance (or on "
        "the /metadata end-point)"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "server"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "The canonical URL for the client capability statement - use "
        "this if the implements is not invoked on an instance (or on "
        "the /metadata end-point)"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "client"
    assert inst.parameter[1].type == "uri"
    assert inst.parameter[1].use == "in"
    assert (
        inst.parameter[2].documentation
        == "The client capability statement, provided inline"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "resource"
    assert inst.parameter[2].type == "CapabilityStatement"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == "Outcome of the CapabilityStatement test"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 1
    assert inst.parameter[3].name == "return"
    assert inst.parameter[3].type == "OperationOutcome"
    assert inst.parameter[3].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CapabilityStatement"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-implements"
            }
        ).valueUri
    )


def test_operationdefinition_4(base_settings):
    """No. 4 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-capabilitystatement-implements(CapabilityStatement-implements).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-capabilitystatement-implements(CapabilityStatement-implements).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_4(inst2)


def impl_operationdefinition_5(inst):
    assert inst.code == "subset"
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
        "This operation asks the server to return a subset of the "
        "CapabilityStatement resource - just the REST parts that "
        "relate to a set of nominated resources - the resources that "
        "the client is interested in"
    )
    assert inst.id == "CapabilityStatement-subset"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Fetch a subset of the CapabilityStatement resource"
    assert inst.parameter[0].documentation == (
        "The canonical URL - use this if the subset is not invoked on"
        " an instance (or on the /metadata end-point)"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "server"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "A resource that the client would like to include in the " "return"
    )
    assert inst.parameter[1].max == "*"
    assert inst.parameter[1].min == 1
    assert inst.parameter[1].name == "resource"
    assert inst.parameter[1].type == "code"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "The subsetted CapabilityStatement resource that is returned."
        " This should be tagged with the SUBSETTED code"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 1
    assert inst.parameter[2].name == "return"
    assert inst.parameter[2].type == "CapabilityStatement"
    assert inst.parameter[2].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CapabilityStatement"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-subset"
            }
        ).valueUri
    )


def test_operationdefinition_5(base_settings):
    """No. 5 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-capabilitystatement-subset(CapabilityStatement-subset).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-capabilitystatement-subset(CapabilityStatement-subset).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_5(inst2)


def impl_operationdefinition_6(inst):
    assert inst.code == "compose"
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
    assert inst.id == "CodeSystem-compose"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Code Composition based on supplied properties"
    assert inst.parameter[0].documentation == (
        "The system in which composition is to be performed. This "
        "must be provided unless the operation is invoked on a code "
        "system instance"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "system"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "The version of the system for the inferencing to be " "performed"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "version"
    assert inst.parameter[1].type == "string"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "One or more properties that contain information to be "
        "composed into the code"
    )
    assert inst.parameter[2].max == "*"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "property"
    assert inst.parameter[2].part[0].documentation == "Identifies the property provided"
    assert inst.parameter[2].part[0].max == "1"
    assert inst.parameter[2].part[0].min == 1
    assert inst.parameter[2].part[0].name == "code"
    assert inst.parameter[2].part[0].type == "code"
    assert inst.parameter[2].part[0].use == "in"
    assert (
        inst.parameter[2].part[1].documentation == "The value of the property provided"
    )
    assert inst.parameter[2].part[1].max == "1"
    assert inst.parameter[2].part[1].min == 0
    assert inst.parameter[2].part[1].name == "value"
    assert inst.parameter[2].part[1].type == "code"
    assert inst.parameter[2].part[1].use == "in"
    assert inst.parameter[2].part[2].documentation == (
        "Nested Properties (mainly used for SNOMED CT composition, "
        "for relationship Groups)"
    )
    assert inst.parameter[2].part[2].max == "*"
    assert inst.parameter[2].part[2].min == 0
    assert inst.parameter[2].part[2].name == "subproperty"
    assert (
        inst.parameter[2].part[2].part[0].documentation
        == "Identifies the sub-property provided"
    )
    assert inst.parameter[2].part[2].part[0].max == "1"
    assert inst.parameter[2].part[2].part[0].min == 1
    assert inst.parameter[2].part[2].part[0].name == "code"
    assert inst.parameter[2].part[2].part[0].type == "code"
    assert inst.parameter[2].part[2].part[0].use == "in"
    assert (
        inst.parameter[2].part[2].part[1].documentation
        == "The value of the sub-property provided"
    )
    assert inst.parameter[2].part[2].part[1].max == "1"
    assert inst.parameter[2].part[2].part[1].min == 1
    assert inst.parameter[2].part[2].part[1].name == "value"
    assert inst.parameter[2].part[2].part[1].type == "code"
    assert inst.parameter[2].part[2].part[1].use == "in"
    assert inst.parameter[2].part[2].use == "in"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 1
    assert inst.parameter[3].name == "exact"
    assert inst.parameter[3].type == "boolean"
    assert inst.parameter[3].use == "in"
    assert inst.parameter[4].documentation == (
        "Post-coordinated expressions are allowed to be returned in "
        "the matching codes (mainly for SNOMED CT). Default = false"
    )
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "compositional"
    assert inst.parameter[4].type == "boolean"
    assert inst.parameter[4].use == "in"
    assert inst.parameter[5].documentation == (
        "Concepts returned by the server as a result of the " "inferencing operation"
    )
    assert inst.parameter[5].max == "*"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "match"
    assert (
        inst.parameter[5].part[0].documentation
        == "A code that matches the properties provided"
    )
    assert inst.parameter[5].part[0].max == "1"
    assert inst.parameter[5].part[0].min == 1
    assert inst.parameter[5].part[0].name == "code"
    assert inst.parameter[5].part[0].type == "Coding"
    assert inst.parameter[5].part[0].use == "out"
    assert inst.parameter[5].part[1].documentation == (
        "One or more properties that contain properties that could "
        "not be matched into the code"
    )
    assert inst.parameter[5].part[1].max == "*"
    assert inst.parameter[5].part[1].min == 0
    assert inst.parameter[5].part[1].name == "unmatched"
    assert (
        inst.parameter[5].part[1].part[0].documentation
        == "Identifies the property provided"
    )
    assert inst.parameter[5].part[1].part[0].max == "1"
    assert inst.parameter[5].part[1].part[0].min == 1
    assert inst.parameter[5].part[1].part[0].name == "code"
    assert inst.parameter[5].part[1].part[0].type == "code"
    assert inst.parameter[5].part[1].part[0].use == "out"
    assert (
        inst.parameter[5].part[1].part[1].documentation
        == "The value of the property provided"
    )
    assert inst.parameter[5].part[1].part[1].max == "1"
    assert inst.parameter[5].part[1].part[1].min == 1
    assert inst.parameter[5].part[1].part[1].name == "value"
    assert inst.parameter[5].part[1].part[1].type == "code"
    assert inst.parameter[5].part[1].part[1].use == "out"
    assert inst.parameter[5].part[1].part[2].documentation == (
        "Nested Properties (mainly used for SNOMED CT composition, "
        "for relationship Groups)"
    )
    assert inst.parameter[5].part[1].part[2].max == "*"
    assert inst.parameter[5].part[1].part[2].min == 0
    assert inst.parameter[5].part[1].part[2].name == "property"
    assert (
        inst.parameter[5].part[1].part[2].part[0].documentation
        == "Identifies the sub-property provided"
    )
    assert inst.parameter[5].part[1].part[2].part[0].max == "1"
    assert inst.parameter[5].part[1].part[2].part[0].min == 1
    assert inst.parameter[5].part[1].part[2].part[0].name == "code"
    assert inst.parameter[5].part[1].part[2].part[0].type == "code"
    assert inst.parameter[5].part[1].part[2].part[0].use == "out"
    assert (
        inst.parameter[5].part[1].part[2].part[1].documentation
        == "The value of the sub-property provided"
    )
    assert inst.parameter[5].part[1].part[2].part[1].max == "1"
    assert inst.parameter[5].part[1].part[2].part[1].min == 1
    assert inst.parameter[5].part[1].part[2].part[1].name == "value"
    assert inst.parameter[5].part[1].part[2].part[1].type == "code"
    assert inst.parameter[5].part[1].part[2].part[1].use == "out"
    assert inst.parameter[5].part[1].part[2].use == "out"
    assert inst.parameter[5].part[1].use == "out"
    assert inst.parameter[5].part[2].documentation == (
        "Information about the quality of the match, if operation is " "for a human"
    )
    assert inst.parameter[5].part[2].max == "1"
    assert inst.parameter[5].part[2].min == 0
    assert inst.parameter[5].part[2].name == "comment"
    assert inst.parameter[5].part[2].type == "string"
    assert inst.parameter[5].part[2].use == "out"
    assert inst.parameter[5].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CodeSystem"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/CodeSystem-compose"}
        ).valueUri
    )


def test_operationdefinition_6(base_settings):
    """No. 6 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-codesystem-compose(CodeSystem-compose).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-codesystem-compose(CodeSystem-compose).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_6(inst2)


def impl_operationdefinition_7(inst):
    assert inst.code == "lookup"
    assert inst.comment == (
        "Note that the $lookup operation is more than just a code "
        "system search  - the server finds the concept, and gathers "
        "the return information from the underlying code system "
        "definitions."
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
    assert inst.id == "CodeSystem-lookup"
    assert inst.instance is False
    assert inst.kind == "operation"
    assert inst.name == "Concept Look Up & Decomposition"
    assert inst.parameter[0].documentation == (
        "The code that is to be located. If a code is provided, a "
        "system must be provided"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "code"
    assert inst.parameter[0].type == "code"
    assert inst.parameter[0].use == "in"
    assert (
        inst.parameter[1].documentation
        == "The system for the code that is to be located"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "system"
    assert inst.parameter[1].type == "uri"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "The version of the system, if one was provided in the source" " data"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "version"
    assert inst.parameter[2].type == "string"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == "A coding to look up"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 0
    assert inst.parameter[3].name == "coding"
    assert inst.parameter[3].type == "Coding"
    assert inst.parameter[3].use == "in"
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "date"
    assert inst.parameter[4].type == "dateTime"
    assert inst.parameter[4].use == "in"
    assert inst.parameter[5].documentation == (
        "The requested language for display (see " "ExpansionProfile.displayLanguage)"
    )
    assert inst.parameter[5].max == "1"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "displayLanguage"
    assert inst.parameter[5].type == "code"
    assert inst.parameter[5].use == "in"
    assert inst.parameter[6].max == "*"
    assert inst.parameter[6].min == 0
    assert inst.parameter[6].name == "property"
    assert inst.parameter[6].type == "code"
    assert inst.parameter[6].use == "in"
    assert inst.parameter[7].documentation == "A display name for the code system"
    assert inst.parameter[7].max == "1"
    assert inst.parameter[7].min == 1
    assert inst.parameter[7].name == "name"
    assert inst.parameter[7].type == "string"
    assert inst.parameter[7].use == "out"
    assert (
        inst.parameter[8].documentation == "The version that these details are based on"
    )
    assert inst.parameter[8].max == "1"
    assert inst.parameter[8].min == 0
    assert inst.parameter[8].name == "version"
    assert inst.parameter[8].type == "string"
    assert inst.parameter[8].use == "out"
    assert inst.parameter[9].documentation == "The preferred display for this concept"
    assert inst.parameter[9].max == "1"
    assert inst.parameter[9].min == 1
    assert inst.parameter[9].name == "display"
    assert inst.parameter[9].type == "string"
    assert inst.parameter[9].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CodeSystem"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/CodeSystem-lookup"}
        ).valueUri
    )


def test_operationdefinition_7(base_settings):
    """No. 7 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-codesystem-lookup(CodeSystem-lookup).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-codesystem-lookup(CodeSystem-lookup).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_7(inst2)


def impl_operationdefinition_8(inst):
    assert inst.code == "subsumes"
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
        "Test the subsumption relationship between code/Coding A and "
        "code/Coding B given the semantics of subsumption in the "
        "underlying code system (see hierarchyMeaning)"
    )
    assert inst.id == "CodeSystem-subsumes"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Subsumption Testing"
    assert inst.parameter[0].documentation == (
        'The "A" code that is to be tested. If a code is provided, '
        "a system must be provided"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "codeA"
    assert inst.parameter[0].type == "code"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        'The "B" code that is to be tested. If a code is provided, '
        "a system must be provided"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "codeB"
    assert inst.parameter[1].type == "code"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "The code system in which subsumption testing is to be "
        "performed. This must be provided unless the operation is "
        "invoked on a code system instance"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "system"
    assert inst.parameter[2].type == "uri"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == (
        "The version of the code system, if one was provided in the " "source data"
    )
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 0
    assert inst.parameter[3].name == "version"
    assert inst.parameter[3].type == "string"
    assert inst.parameter[3].use == "in"
    assert inst.parameter[4].documentation == (
        'The "A" Coding that is to be tested. The code system does '
        "not have to match the specified subsumption code system, but"
        " the relationships between the code systems must be well "
        "established"
    )
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "codingA"
    assert inst.parameter[4].type == "Coding"
    assert inst.parameter[4].use == "in"
    assert inst.parameter[5].documentation == (
        'The "B" Coding that is to be tested. The code system does '
        "not have to match the specified subsumption code system, but"
        " the relationships between the code systems must be well "
        "established"
    )
    assert inst.parameter[5].max == "1"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "codingB"
    assert inst.parameter[5].type == "Coding"
    assert inst.parameter[5].use == "in"
    assert inst.parameter[6].max == "1"
    assert inst.parameter[6].min == 1
    assert inst.parameter[6].name == "outcome"
    assert inst.parameter[6].type == "code"
    assert inst.parameter[6].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CodeSystem"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/CodeSystem-subsumes"}
        ).valueUri
    )


def test_operationdefinition_8(base_settings):
    """No. 8 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-codesystem-subsumes(CodeSystem-subsumes).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-codesystem-subsumes(CodeSystem-subsumes).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_8(inst2)


def impl_operationdefinition_9(inst):
    assert inst.code == "document"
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
    assert inst.id == "Composition-document"
    assert inst.instance is True
    assert inst.kind == "operation"
    assert inst.name == "Generate a Document"
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "persist"
    assert inst.parameter[0].type == "boolean"
    assert inst.parameter[0].use == "in"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "Composition"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "generated"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/Composition-document"}
        ).valueUri
    )


def test_operationdefinition_9(base_settings):
    """No. 9 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-composition-document(Composition-document).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-composition-document(Composition-document).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_9(inst2)


def impl_operationdefinition_10(inst):
    assert inst.code == "closure"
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
    assert inst.id == "ConceptMap-closure"
    assert inst.instance is False
    assert inst.kind == "operation"
    assert inst.name == "Closure Table Maintenance"
    assert inst.parameter[0].documentation == (
        "The name that defines the particular context for the "
        "subsumption based closure table"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "name"
    assert inst.parameter[0].type == "string"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == "Concepts to add to the closure table"
    assert inst.parameter[1].max == "*"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "concept"
    assert inst.parameter[1].type == "Coding"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == (
        "A request to resynchronise - request to send all new entries"
        " since the nominated version was sent by the server"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "version"
    assert inst.parameter[2].type == "id"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 1
    assert inst.parameter[3].name == "return"
    assert inst.parameter[3].type == "ConceptMap"
    assert inst.parameter[3].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "ConceptMap"
    assert inst.status == "draft"
    assert inst.system is True
    assert inst.text.status == "generated"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/ConceptMap-closure"}
        ).valueUri
    )


def test_operationdefinition_10(base_settings):
    """No. 10 tests collection for OperationDefinition.
    Test File: operationdefinition-operation-conceptmap-closure(ConceptMap-closure).json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operationdefinition-operation-conceptmap-closure(ConceptMap-closure).json"
    )
    inst = operationdefinition.OperationDefinition.model_validate_json(
        filename.read_bytes()
    )
    assert "OperationDefinition" == inst.get_resource_type()

    impl_operationdefinition_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "OperationDefinition" == data["resourceType"]

    inst2 = operationdefinition.OperationDefinition(**data)
    impl_operationdefinition_10(inst2)
