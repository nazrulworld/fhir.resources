# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/OperationDefinition
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import operationdefinition
from .conftest import ExternalValidatorModel


def impl_operationdefinition_1(inst):
    assert inst.affectsState is False
    assert inst.code == "apply"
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
    assert inst.description == (
        "The apply operation applies a definition in a specific " "context"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 3
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "ActivityDefinition-apply"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Apply"
    assert inst.parameter[0].documentation == (
        "The activity definition to apply. If the operation is "
        "invoked on an instance, this parameter is not allowed. If "
        "the operation is invoked at the type level, this parameter "
        "is required"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "activityDefinition"
    assert inst.parameter[0].scope[0] == "type"
    assert inst.parameter[0].type == "ActivityDefinition"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].max == "*"
    assert inst.parameter[1].min == 1
    assert inst.parameter[1].name == "subject"
    assert inst.parameter[1].searchType == "reference"
    assert inst.parameter[1].type == "string"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].documentation == "The encounter in context, if any"
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "encounter"
    assert inst.parameter[2].searchType == "reference"
    assert inst.parameter[2].type == "string"
    assert inst.parameter[2].use == "in"
    assert inst.parameter[3].documentation == "The practitioner in context"
    assert inst.parameter[3].max == "1"
    assert inst.parameter[3].min == 0
    assert inst.parameter[3].name == "practitioner"
    assert inst.parameter[3].searchType == "reference"
    assert inst.parameter[3].type == "string"
    assert inst.parameter[3].use == "in"
    assert inst.parameter[4].documentation == "The organization in context"
    assert inst.parameter[4].max == "1"
    assert inst.parameter[4].min == 0
    assert inst.parameter[4].name == "organization"
    assert inst.parameter[4].searchType == "reference"
    assert inst.parameter[4].type == "string"
    assert inst.parameter[4].use == "in"
    assert inst.parameter[5].documentation == (
        "The type of user initiating the request, e.g. patient, "
        "healthcare provider, or specific type of healthcare provider"
        " (physician, nurse, etc.)"
    )
    assert inst.parameter[5].max == "1"
    assert inst.parameter[5].min == 0
    assert inst.parameter[5].name == "userType"
    assert inst.parameter[5].type == "CodeableConcept"
    assert inst.parameter[5].use == "in"
    assert (
        inst.parameter[6].documentation
        == "Preferred language of the person using the system"
    )
    assert inst.parameter[6].max == "1"
    assert inst.parameter[6].min == 0
    assert inst.parameter[6].name == "userLanguage"
    assert inst.parameter[6].type == "CodeableConcept"
    assert inst.parameter[6].use == "in"
    assert inst.parameter[7].max == "1"
    assert inst.parameter[7].min == 0
    assert inst.parameter[7].name == "userTaskContext"
    assert inst.parameter[7].type == "CodeableConcept"
    assert inst.parameter[7].use == "in"
    assert inst.parameter[8].documentation == (
        "The current setting of the request (inpatient, outpatient, " "etc.)"
    )
    assert inst.parameter[8].max == "1"
    assert inst.parameter[8].min == 0
    assert inst.parameter[8].name == "setting"
    assert inst.parameter[8].type == "CodeableConcept"
    assert inst.parameter[8].use == "in"
    assert (
        inst.parameter[9].documentation
        == "Additional detail about the setting of the request, if any"
    )
    assert inst.parameter[9].max == "1"
    assert inst.parameter[9].min == 0
    assert inst.parameter[9].name == "settingContext"
    assert inst.parameter[9].type == "CodeableConcept"
    assert inst.parameter[9].use == "in"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "ActivityDefinition"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "extensions"
    assert inst.title == "Apply"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/ActivityDefinition-apply"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_1(base_settings):
    """No. 1 tests collection for OperationDefinition.
    Test File: operation-activitydefinition-apply.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "operation-activitydefinition-apply.json"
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
    assert inst.affectsState is False
    assert inst.code == "data-requirements"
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
    assert inst.description == (
        "The data-requirements operation aggregates and returns the "
        "parameters and data requirements for the activity definition"
        " and all its dependencies as a single module definition "
        "library"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 3
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "ActivityDefinition-data-requirements"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "DataRequirements"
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
    assert inst.text.status == "extensions"
    assert inst.title == "Data Requirements"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/ActivityDefinition-data-requirements"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_2(base_settings):
    """No. 2 tests collection for OperationDefinition.
    Test File: operation-activitydefinition-data-requirements.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operation-activitydefinition-data-requirements.json"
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
    assert inst.affectsState is False
    assert inst.code == "current-canonical"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 1
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CanonicalResource-current-canonical"
    assert inst.instance is False
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "CurrentCanonical"
    assert (
        inst.parameter[0].documentation
        == "This is the canonical URL (with no version declared)"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "url"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "The statuses to allow to be returned. If no status codes are"
        " provided, then any status is ok"
    )
    assert inst.parameter[1].max == "*"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "status"
    assert inst.parameter[1].type == "code"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 0
    assert inst.parameter[2].name == "result"
    assert inst.parameter[2].type == "CanonicalResource"
    assert inst.parameter[2].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CanonicalResource"
    assert inst.status == "draft"
    assert inst.system is True
    assert inst.text.status == "extensions"
    assert inst.title == (
        "Fetch the current version of a canonical resource (based on "
        "canonical versioning)"
    )
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CanonicalResource-current-canonical"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_3(base_settings):
    """No. 3 tests collection for OperationDefinition.
    Test File: operation-canonicalresource-current-canonical.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operation-canonicalresource-current-canonical.json"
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
    assert inst.affectsState is False
    assert inst.code == "conforms"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 5
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CapabilityStatement-conforms"
    assert inst.instance is False
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Conforms"
    assert inst.parameter[0].documentation == (
        "A canonical reference to the left-hand system's capability " "statement"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "left"
    assert inst.parameter[0].type == "canonical"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "A canonical reference to the right-hand system's capability " "statement"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "right"
    assert inst.parameter[1].type == "canonical"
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
    assert inst.text.status == "extensions"
    assert inst.title == "Test if a server implements a client's required operations"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-conforms"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_4(base_settings):
    """No. 4 tests collection for OperationDefinition.
    Test File: operation-capabilitystatement-conforms.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operation-capabilitystatement-conforms.json"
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
    assert inst.affectsState is False
    assert inst.code == "implements"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 5
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CapabilityStatement-implements"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Implements"
    assert inst.parameter[0].documentation == (
        "A canonical reference to the server capability statement - "
        "use this if the implements is not invoked on an instance (or"
        " on the /metadata end-point)"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "server"
    assert inst.parameter[0].type == "canonical"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "A canonical reference to the client capability statement - "
        "use this if the implements is not invoked on an instance (or"
        " on the /metadata end-point)"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "client"
    assert inst.parameter[1].type == "canonical"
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
    assert inst.text.status == "extensions"
    assert inst.title == "Test if a server implements a client's required operations"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-implements"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_5(base_settings):
    """No. 5 tests collection for OperationDefinition.
    Test File: operation-capabilitystatement-implements.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operation-capabilitystatement-implements.json"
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
    assert inst.affectsState is False
    assert inst.code == "subset"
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
    assert inst.description == (
        "This operation asks the server to return a subset of the "
        "CapabilityStatement resource - just the REST parts that "
        "relate to a set of nominated resources - the resources that "
        "the client is interested in"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 5
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CapabilityStatement-subset"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Subset"
    assert inst.parameter[0].documentation == (
        "The canonical URL - use this if the subset is not invoked on"
        " an instance (or on the /metadata end-point)"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "server"
    assert inst.parameter[0].scope[0] == "type"
    assert inst.parameter[0].scope[1] == "system"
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
    assert inst.text.status == "extensions"
    assert inst.title == "Fetch a subset of the CapabilityStatement resource"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-subset"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_6(base_settings):
    """No. 6 tests collection for OperationDefinition.
    Test File: operation-capabilitystatement-subset.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "operation-capabilitystatement-subset.json"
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
    assert inst.affectsState is False
    assert inst.code == "versions"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 5
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CapabilityStatement-versions"
    assert inst.instance is False
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Versions"
    assert inst.parameter[0].documentation == (
        "A version supported by the server. Use the major.minor " "version like 3.0"
    )
    assert inst.parameter[0].max == "*"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "version"
    assert inst.parameter[0].type == "code"
    assert inst.parameter[0].use == "out"
    assert inst.parameter[1].binding.strength == "required"
    assert (
        inst.parameter[1].binding.valueSet
        == "http://hl7.org/fhir/ValueSet/FHIR-version|5.0.0"
    )
    assert inst.parameter[1].documentation == (
        "The default version for the server. Use the major.minor " "version like 3.0"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 1
    assert inst.parameter[1].name == "default"
    assert inst.parameter[1].type == "code"
    assert inst.parameter[1].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "CapabilityStatement"
    assert inst.status == "draft"
    assert inst.system is True
    assert inst.text.status == "extensions"
    assert inst.title == "Discover what versions a server supports"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CapabilityStatement-versions"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_7(base_settings):
    """No. 7 tests collection for OperationDefinition.
    Test File: operation-capabilitystatement-versions.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "operation-capabilitystatement-versions.json"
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
    assert inst.affectsState is True
    assert inst.code == "apply"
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
    assert inst.description == (
        "The apply operation applies a definition in a specific " "context"
    )
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 0
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "ChargeItemDefinition-apply"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Apply"
    assert (
        inst.parameter[0].documentation
        == "The ChargeItem on which the definition is to ba applies"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "chargeItem"
    assert (
        inst.parameter[0].targetProfile[0]
        == "http://hl7.org/fhir/StructureDefinition/ChargeItem"
    )
    assert inst.parameter[0].type == "Reference"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == "The account in context, if any"
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "account"
    assert (
        inst.parameter[1].targetProfile[0]
        == "http://hl7.org/fhir/StructureDefinition/Account"
    )
    assert inst.parameter[1].type == "Reference"
    assert inst.parameter[1].use == "in"
    assert (
        inst.parameter[2].documentation
        == "The resource that is the result of applying the definition"
    )
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 1
    assert inst.parameter[2].name == "return"
    assert inst.parameter[2].type == "Resource"
    assert inst.parameter[2].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "ChargeItemDefinition"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "extensions"
    assert inst.title == "Apply"
    assert inst.type is False
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/ChargeItemDefinition-apply"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_8(base_settings):
    """No. 8 tests collection for OperationDefinition.
    Test File: operation-chargeitemdefinition-apply.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "operation-chargeitemdefinition-apply.json"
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
    assert inst.affectsState is True
    assert inst.code == "submit"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 2
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "Claim-submit"
    assert inst.instance is False
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "Submit"
    assert inst.parameter[0].documentation == (
        "A Claim resource or Bundle of claims, either as individual "
        "Claim resources or as Bundles each containing a single Claim"
        " plus referenced resources."
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "resource"
    assert inst.parameter[0].type == "Resource"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "A ClaimResponse resource or Bundle of claim responses, "
        "either as individual ClaimResponse resources or as Bundles "
        "each containing a single ClaimResponse plus referenced "
        "resources."
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 1
    assert inst.parameter[1].name == "return"
    assert inst.parameter[1].type == "Resource"
    assert inst.parameter[1].use == "out"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.resource[0] == "Claim"
    assert inst.status == "draft"
    assert inst.system is False
    assert inst.text.status == "extensions"
    assert inst.title == "Submit a Claim resource for adjudication"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/OperationDefinition/Claim-submit"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_9(base_settings):
    """No. 9 tests collection for OperationDefinition.
    Test File: operation-claim-submit.json
    """
    filename = base_settings["unittest_data_dir"] / "operation-claim-submit.json"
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
    assert inst.affectsState is False
    assert inst.code == "find-matches"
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
    assert inst.experimental is False
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-fmm"
            }
        ).valueUri
    )
    assert inst.extension[0].valueInteger == 0
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/structuredefinition-standards-status"
            }
        ).valueUri
    )
    assert inst.extension[1].valueCode == "trial-use"
    assert inst.id == "CodeSystem-find-matches"
    assert inst.instance is True
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.kind == "operation"
    assert inst.name == "FindMatches"
    assert inst.parameter[0].documentation == (
        "The system in which composition is to be performed. This "
        "must be provided unless the operation is invoked on a code "
        "system instance"
    )
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 0
    assert inst.parameter[0].name == "system"
    assert inst.parameter[0].scope[0] == "type"
    assert inst.parameter[0].type == "uri"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].documentation == (
        "The version of the system for the inferencing to be " "performed"
    )
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 0
    assert inst.parameter[1].name == "version"
    assert inst.parameter[1].scope[0] == "type"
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
    assert (
        inst.parameter[2].part[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[0].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "Coding"}).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[1].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "boolean"}).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[2].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "code"}).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[3].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "dateTime"}).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[4].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[4].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "integer"}).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[5].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[1].extension[5].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "string"}).valueUri
    )
    assert inst.parameter[2].part[1].max == "1"
    assert inst.parameter[2].part[1].min == 0
    assert inst.parameter[2].part[1].name == "value"
    assert inst.parameter[2].part[1].type == "Element"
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
    assert (
        inst.parameter[2].part[2].part[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[0].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "Coding"}).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[1].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "boolean"}).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[2].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "code"}).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[3].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "dateTime"}).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[4].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[4].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "integer"}).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[5].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[2].part[2].part[1].extension[5].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "string"}).valueUri
    )
    assert inst.parameter[2].part[2].part[1].max == "1"
    assert inst.parameter[2].part[2].part[1].min == 1
    assert inst.parameter[2].part[2].part[1].name == "value"
    assert inst.parameter[2].part[2].part[1].type == "Element"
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
    assert (
        inst.parameter[5].part[1].part[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[0].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "Coding"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[1].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "boolean"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[2].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "code"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[3].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "dateTime"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[4].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[4].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "integer"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[5].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[1].extension[5].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "string"}).valueUri
    )
    assert inst.parameter[5].part[1].part[1].max == "1"
    assert inst.parameter[5].part[1].part[1].min == 1
    assert inst.parameter[5].part[1].part[1].name == "value"
    assert inst.parameter[5].part[1].part[1].type == "Element"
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
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[0].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "Coding"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[1].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "boolean"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[2].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "code"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[3].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[3].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "dateTime"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[4].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[4].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "integer"}).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[5].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/StructureDefinition/operationdefinition-allowed-type"
            }
        ).valueUri
    )
    assert (
        inst.parameter[5].part[1].part[2].part[1].extension[5].valueUri
        == ExternalValidatorModel.model_validate({"valueUri": "string"}).valueUri
    )
    assert inst.parameter[5].part[1].part[2].part[1].max == "1"
    assert inst.parameter[5].part[1].part[2].part[1].min == 1
    assert inst.parameter[5].part[1].part[2].part[1].name == "value"
    assert inst.parameter[5].part[1].part[2].part[1].type == "Element"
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
    assert inst.text.status == "extensions"
    assert inst.title == "Finding codes based on supplied properties"
    assert inst.type is True
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/OperationDefinition/CodeSystem-find-matches"
            }
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_operationdefinition_10(base_settings):
    """No. 10 tests collection for OperationDefinition.
    Test File: operation-codesystem-find-matches.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "operation-codesystem-find-matches.json"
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
