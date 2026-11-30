# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Library
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import library
from .conftest import ExternalValidatorModel


def impl_library_1(inst):
    assert inst.content[0].contentType == "text/cql"
    assert inst.content[1].contentType == "application/elm+xml"
    assert inst.dataRequirement[0].type == "Patient"
    assert inst.dataRequirement[1].codeFilter[0].code[0].code == "diagnosis"
    assert inst.dataRequirement[1].codeFilter[0].path == "category"
    assert inst.dataRequirement[1].codeFilter[1].code[0].code == "confirmed"
    assert inst.dataRequirement[1].codeFilter[1].path == "clinicalStatus"
    assert inst.dataRequirement[1].codeFilter[2].path == "code"
    assert (
        inst.dataRequirement[1].codeFilter[2].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.102.12.1011"
    )
    assert inst.dataRequirement[1].type == "Condition"
    assert inst.dataRequirement[2].codeFilter[0].code[0].code == "diagnosis"
    assert inst.dataRequirement[2].codeFilter[0].path == "category"
    assert inst.dataRequirement[2].codeFilter[1].code[0].code == "confirmed"
    assert inst.dataRequirement[2].codeFilter[1].path == "clinicalStatus"
    assert inst.dataRequirement[2].codeFilter[2].path == "code"
    assert (
        inst.dataRequirement[2].codeFilter[2].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.102.12.1012"
    )
    assert inst.dataRequirement[2].type == "Condition"
    assert inst.dataRequirement[3].codeFilter[0].code[0].code == "finished"
    assert inst.dataRequirement[3].codeFilter[0].path == "status"
    assert inst.dataRequirement[3].codeFilter[1].code[0].code == "ambulatory"
    assert inst.dataRequirement[3].codeFilter[1].path == "class"
    assert inst.dataRequirement[3].codeFilter[2].path == "type"
    assert (
        inst.dataRequirement[3].codeFilter[2].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.101.12.1061"
    )
    assert inst.dataRequirement[3].type == "Encounter"
    assert inst.dataRequirement[4].codeFilter[0].path == "diagnosis"
    assert (
        inst.dataRequirement[4].codeFilter[0].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.198.12.1012"
    )
    assert inst.dataRequirement[4].type == "DiagnosticReport"
    assert inst.dataRequirement[5].codeFilter[0].path == "code"
    assert (
        inst.dataRequirement[5].codeFilter[0].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.196.12.1001"
    )
    assert inst.dataRequirement[5].type == "Medication"
    assert inst.dataRequirement[6].codeFilter[0].code[0].code == "active"
    assert inst.dataRequirement[6].codeFilter[0].path == "status"
    assert inst.dataRequirement[6].codeFilter[1].path == "medication.code"
    assert (
        inst.dataRequirement[6].codeFilter[1].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.196.12.1001"
    )
    assert inst.dataRequirement[6].type == "MedicationRequest"
    assert inst.dataRequirement[7].codeFilter[0].code[0].code == "completed"
    assert inst.dataRequirement[7].codeFilter[0].path == "status"
    assert inst.dataRequirement[7].codeFilter[1].path == "medication.code"
    assert (
        inst.dataRequirement[7].codeFilter[1].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.196.12.1001"
    )
    assert inst.dataRequirement[7].type == "MedicationStatement"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-07-22"}
        ).valueDateTime
    )
    assert inst.description == (
        "Logic for CMS 146: Appropriate Testing for Children with " "Pharyngitis"
    )
    assert inst.experimental is True
    assert inst.id == "library-cms146-example"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "CMS146"
    assert inst.name == "CMS146"
    assert (
        inst.relatedArtifact[0].resource
        == "http://hl7.org/fhir/Library/library-quick-model-definition"
    )
    assert inst.relatedArtifact[0].type == "depends-on"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "CMS146: Appropriate Testing for Children with Pharyngitis"
    assert inst.type.coding[0].code == "logic-library"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Library/library-cms146-example"}
        ).valueUri
    )
    assert inst.version == "2.0.0"


def test_library_1(base_settings):
    """No. 1 tests collection for Library.
    Test File: library-cms146-example.json
    """
    filename = base_settings["unittest_data_dir"] / "library-cms146-example.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_1(inst2)


def impl_library_2(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-03-10"}
        ).valueDateTime
    )
    assert inst.description == (
        "Artifacts required for implementation of Zika Virus " "Management"
    )
    assert inst.experimental is True
    assert inst.id == "composition-example"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "Zika Artifacts"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.relatedArtifact[0].resource == (
        "http://example.org/fhir/ActivityDefinition/administer-zika-"
        "virus-exposure-assessment"
    )
    assert inst.relatedArtifact[0].type == "composed-of"
    assert inst.relatedArtifact[1].resource == (
        "http://example.org/fhir/ActivityDefinition/order-serum-zika-"
        "dengue-virus-igm"
    )
    assert inst.relatedArtifact[1].type == "composed-of"
    assert inst.relatedArtifact[2].resource == (
        "http://example.org/fhir/ActivityDefinition/provide-mosquito-"
        "prevention-advice"
    )
    assert inst.relatedArtifact[2].type == "composed-of"
    assert inst.relatedArtifact[3].resource == (
        "http://example.org/fhir/Library/zika-virus-intervention-" "logic"
    )
    assert inst.relatedArtifact[3].type == "composed-of"
    assert inst.relatedArtifact[4].resource == (
        "http://example.org/fhir/PlanDefinition/zika-virus-" "intervention"
    )
    assert inst.relatedArtifact[4].type == "composed-of"
    assert inst.relatedArtifact[5].resource == (
        "http://hl7.org/fhir/Questionnaire/zika-virus-exposure-" "assessment"
    )
    assert inst.relatedArtifact[5].type == "composed-of"
    assert (
        inst.relatedArtifact[6].document.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://www.cdc.gov/mmwr/volumes/65/wr/mm6539e1.htm?s_cid=mm6539e1_w"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[6].type == "derived-from"
    assert (
        inst.relatedArtifact[6].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://www.cdc.gov/mmwr/volumes/65/wr/mm6539e1.htm?s_cid=mm6539e1_w"
            }
        ).valueUrl
    )
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Zika Artifacts"
    assert inst.topic[0].text == "Zika Virus Management"
    assert inst.type.coding[0].code == "asset-collection"
    assert inst.version == "1.0.0"


def test_library_2(base_settings):
    """No. 2 tests collection for Library.
    Test File: library-composition-example.json
    """
    filename = base_settings["unittest_data_dir"] / "library-composition-example.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_2(inst2)


def impl_library_3(inst):
    assert inst.content[0].contentType == "text/cql"
    assert inst.dataRequirement[0].codeFilter[0].path == "code"
    assert (
        inst.dataRequirement[0].codeFilter[0].valueSet
        == "urn:oid:2.16.840.1.113883.3.464.1003.111.12.1006"
    )
    assert inst.dataRequirement[0].type == "Condition"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-07-22"}
        ).valueDateTime
    )
    assert (
        inst.description
        == "Common Logic for adherence to Chlamydia Screening guidelines"
    )
    assert inst.experimental is True
    assert inst.id == "example"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "ChalmydiaScreening_Common"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.relatedArtifact[0].resource
        == "http://hl7.org/fhir/Library/library-quick-model-definition"
    )
    assert inst.relatedArtifact[0].type == "depends-on"
    assert inst.status == "draft"
    assert inst.text.status == "generated"
    assert inst.title == "Chlamydia Screening Common Library"
    assert inst.topic[0].text == "Chlamydia Screening"
    assert inst.type.coding[0].code == "logic-library"
    assert inst.version == "2.0.0"


def test_library_3(base_settings):
    """No. 3 tests collection for Library.
    Test File: library-example.json
    """
    filename = base_settings["unittest_data_dir"] / "library-example.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_3(inst2)


def impl_library_4(inst):
    assert inst.content[0].contentType == "text/cql"
    assert (
        inst.content[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://cqlrepository.org/CMS9v4_CDS.cql"}
        ).valueUrl
    )
    assert inst.dataRequirement[0].codeFilter[0].path == "code"
    assert (
        inst.dataRequirement[0].codeFilter[0].valueSet
        == "urn:oid:2.16.840.1.113883.3.117.1.7.1.25"
    )
    assert inst.dataRequirement[0].type == "Condition"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-03-08"}
        ).valueDateTime
    )
    assert inst.description == (
        "Decision support logic for improving outcomes for exclusive "
        "breastmilk feeding of newborns"
    )
    assert inst.experimental is True
    assert inst.id == "library-exclusive-breastfeeding-cds-logic"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "Exclusive_Breastfeeding_CDS_Logic"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.relatedArtifact[0].resource == (
        "http://example.org/fhir/Library/library-quick-model-" "definition"
    )
    assert inst.relatedArtifact[0].type == "depends-on"
    assert inst.relatedArtifact[1].resource == (
        "http://example.org/fhir/Measure/measure-exclusive-" "breastfeeding"
    )
    assert inst.relatedArtifact[1].type == "derived-from"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Exclusive Breastfeeding CDS Logic"
    assert inst.topic[0].text == "Exclusive Breastfeeding"
    assert inst.type.coding[0].code == "logic-library"
    assert inst.version == "1.0.0"


def test_library_4(base_settings):
    """No. 4 tests collection for Library.
    Test File: library-exclusive-breastfeeding-cds-logic.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "library-exclusive-breastfeeding-cds-logic.json"
    )
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_4(inst2)


def impl_library_5(inst):
    assert inst.content[0].contentType == "text/cql"
    assert (
        inst.content[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://cqlrepository.org/CMS9v4_CQM.cql"}
        ).valueUrl
    )
    assert inst.dataRequirement[0].codeFilter[0].path == "code"
    assert (
        inst.dataRequirement[0].codeFilter[0].valueSet
        == "urn:oid:2.16.840.1.113883.3.117.1.7.1.25"
    )
    assert inst.dataRequirement[0].type == "Condition"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-03-08"}
        ).valueDateTime
    )
    assert inst.description == (
        "Quality measure logic for measuring outcomes for exclusive "
        "breastmilk feeding of newborns"
    )
    assert inst.experimental is True
    assert inst.id == "library-exclusive-breastfeeding-cqm-logic"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "Exclusive_Breastfeeding_CQM_Logic"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.relatedArtifact[0].resource == (
        "http://example.org/fhir/Library/library-quick-model-" "definition"
    )
    assert inst.relatedArtifact[0].type == "depends-on"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Exclusive Breastfeeding CQM Logic"
    assert inst.topic[0].text == "Exclusive Breastfeeding"
    assert inst.type.coding[0].code == "logic-library"
    assert inst.version == "1.0.0"


def test_library_5(base_settings):
    """No. 5 tests collection for Library.
    Test File: library-exclusive-breastfeeding-cqm-logic.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "library-exclusive-breastfeeding-cqm-logic.json"
    )
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_5(inst2)


def impl_library_6(inst):
    assert (
        inst.approvalDate
        == ExternalValidatorModel.model_validate({"valueDate": "2021-03-02"}).valueDate
    )
    assert inst.content[0].contentType == "text/cql"
    assert inst.content[1].contentType == "application/elm+xml"
    assert inst.content[2].contentType == "application/elm+json"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-03-02"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.id == "FHIRHelpers"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "FHIRHelpers"
    assert (
        inst.lastReviewDate
        == ExternalValidatorModel.model_validate({"valueDate": "2021-03-02"}).valueDate
    )
    assert inst.name == "FHIRHelpers"
    assert (
        inst.relatedArtifact[0].document.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://github.com/cqframework/clinical_quality_language/wiki/FHIRHelpers"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[0].type == "documentation"
    assert (
        inst.relatedArtifact[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://github.com/cqframework/clinical_quality_language/wiki/FHIRHelpers"
            }
        ).valueUrl
    )
    assert (
        inst.relatedArtifact[1].resource == "http://hl7.org/fhir/Library/FHIR-ModelInfo"
    )
    assert inst.relatedArtifact[1].type == "depends-on"
    assert (
        inst.relatedArtifact[2].resource
        == "http://hl7.org/fhir/Library/library-fhir-helpers-predecessor"
    )
    assert inst.relatedArtifact[2].type == "predecessor"
    assert inst.status == "active"
    assert inst.title == "FHIR Helpers"
    assert inst.topic[0].text == "FHIR Helpers"
    assert inst.type.coding[0].code == "logic-library"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Library/FHIRHelpers"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_library_6(base_settings):
    """No. 6 tests collection for Library.
    Test File: library-fhir-helpers.json
    """
    filename = base_settings["unittest_data_dir"] / "library-fhir-helpers.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_6(inst2)


def impl_library_7(inst):
    assert (
        inst.approvalDate
        == ExternalValidatorModel.model_validate({"valueDate": "2021-03-02"}).valueDate
    )
    assert inst.content[0].contentType == "application/xml"
    assert (
        inst.content[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://cqlrepository.org/fhirmodel-modelinfo.xml"}
        ).valueUrl
    )
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-07-08"}
        ).valueDateTime
    )
    assert inst.description == "Model definition for the FHIR Model"
    assert inst.experimental is False
    assert inst.id == "FHIR-ModelInfo"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "FHIR"
    assert (
        inst.lastReviewDate
        == ExternalValidatorModel.model_validate({"valueDate": "2021-03-02"}).valueDate
    )
    assert inst.name == "FHIR"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "FHIR Model Definition"
    assert inst.topic[0].text == "FHIR"
    assert inst.type.coding[0].code == "model-definition"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/Library/FHIR-ModelInfo"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_library_7(base_settings):
    """No. 7 tests collection for Library.
    Test File: library-fhir-model-definition.json
    """
    filename = base_settings["unittest_data_dir"] / "library-fhir-model-definition.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_7(inst2)


def impl_library_8(inst):
    assert inst.content[0].contentType == "text/cql"
    assert (
        inst.content[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "library-hiv-indicators-content.cql"}
        ).valueUrl
    )
    assert inst.content[1].contentType == "application/elm+xml"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2018-08-03"}
        ).valueDateTime
    )
    assert inst.description == "HIV Indicators Reporting Example"
    assert inst.experimental is True
    assert inst.id == "hiv-indicators"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://ohie.org/Library/"}
        ).valueUri
    )
    assert inst.identifier[0].value == "hiv-indicators"
    assert (
        inst.relatedArtifact[0].document.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://wiki.ihe.net/index.php/Aggregate_Data_Exchange_-_HIV"}
        ).valueUrl
    )
    assert inst.relatedArtifact[0].type == "derived-from"
    assert (
        inst.relatedArtifact[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://wiki.ihe.net/index.php/Aggregate_Data_Exchange_-_HIV"}
        ).valueUrl
    )
    assert inst.status == "draft"
    assert inst.title == "HIV Indicators"
    assert inst.type.coding[0].code == "logic-library"
    assert inst.type.coding[0].display == "Logic Library"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/library-type"}
        ).valueUri
    )
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://ohie.org/Library/hiv-indicators"}
        ).valueUri
    )
    assert inst.version == "0.0.0"


def test_library_8(base_settings):
    """No. 8 tests collection for Library.
    Test File: library-hiv-indicators.json
    """
    filename = base_settings["unittest_data_dir"] / "library-hiv-indicators.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_8(inst2)


def impl_library_9(inst):
    assert (
        inst.approvalDate
        == ExternalValidatorModel.model_validate({"valueDate": "2016-03-12"}).valueDate
    )
    assert inst.author[0].name == "Motive Medical Intelligence"
    assert inst.author[0].telecom[0].system == "phone"
    assert inst.author[0].telecom[0].use == "work"
    assert inst.author[0].telecom[0].value == "415-362-4007"
    assert inst.author[0].telecom[1].system == "email"
    assert inst.author[0].telecom[1].use == "work"
    assert inst.author[0].telecom[1].value == "info@motivemi.com"
    assert inst.contact[0].telecom[0].system == "phone"
    assert inst.contact[0].telecom[0].use == "work"
    assert inst.contact[0].telecom[0].value == "415-362-4007"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].use == "work"
    assert inst.contact[0].telecom[1].value == "info@motivemi.com"
    assert inst.content[0].contentType == "text/cql"
    assert inst.copyright == (
        "© Copyright 2016 Motive Medical Intelligence. All rights " "reserved."
    )
    assert inst.dataRequirement[0].codeFilter[0].path == "code"
    assert (
        inst.dataRequirement[0].codeFilter[0].valueSet
        == "http://example.org/valueset/1.2.3.4.5"
    )
    assert inst.dataRequirement[0].type == "RiskAssessment"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-07-22"}
        ).valueDateTime
    )
    assert inst.description == "Logic for Suicide Risk Order Sets"
    assert (
        inst.effectivePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-12-31"}
        ).valueDateTime
    )
    assert (
        inst.effectivePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-01"}
        ).valueDateTime
    )
    assert inst.experimental is True
    assert inst.id == "suiciderisk-orderset-logic"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://motivemi.com/artifacts"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "mmi:suiciderisk-orderset-logic"
    assert inst.jurisdiction[0].coding[0].code == "US"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:iso:std:iso:3166"}
        ).valueUri
    )
    assert (
        inst.lastReviewDate
        == ExternalValidatorModel.model_validate({"valueDate": "2016-08-15"}).valueDate
    )
    assert inst.name == "SuicideRiskOrderSetLogic"
    assert inst.parameter[0].max == "1"
    assert inst.parameter[0].min == 1
    assert inst.parameter[0].name == "Patient"
    assert inst.parameter[0].type == "Patient"
    assert inst.parameter[0].use == "in"
    assert inst.parameter[1].max == "1"
    assert inst.parameter[1].min == 1
    assert inst.parameter[1].name == "Encounter"
    assert inst.parameter[1].type == "Encounter"
    assert inst.parameter[1].use == "in"
    assert inst.parameter[2].max == "1"
    assert inst.parameter[2].min == 1
    assert inst.parameter[2].name == "Practitioner"
    assert inst.parameter[2].type == "Practitioner"
    assert inst.parameter[2].use == "in"
    assert inst.publisher == "Motive Medical Intelligence"
    assert inst.relatedArtifact[0].display == (
        "Practice Guideline for the Treatment of Patients with Major "
        "Depressive Disorder"
    )
    assert (
        inst.relatedArtifact[0].document.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "http://psychiatryonline.org/pb/assets/raw/sitewide/practice_guidelines/guidelines/mdd.pdf"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[0].type == "citation"
    assert (
        inst.relatedArtifact[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "http://psychiatryonline.org/pb/assets/raw/sitewide/practice_guidelines/guidelines/mdd.pdf"
            }
        ).valueUrl
    )
    assert (
        inst.relatedArtifact[1].resource
        == "http://hl7.org/fhir/Library/library-fhir-model-definition"
    )
    assert inst.relatedArtifact[1].type == "depends-on"
    assert (
        inst.relatedArtifact[2].resource
        == "http://hl7.org/fhir/Library/library-fhir-helpers"
    )
    assert inst.relatedArtifact[2].type == "depends-on"
    assert inst.relatedArtifact[3].resource == "http://nucc.org/provider-taxonomy"
    assert inst.relatedArtifact[3].type == "depends-on"
    assert inst.relatedArtifact[4].resource == "http://hl7.org/fhir/ValueSet/1.2.3.4.5"
    assert inst.relatedArtifact[4].type == "depends-on"
    assert inst.status == "active"
    assert inst.text.status == "generated"
    assert inst.title == "Suicide Risk Order Set Logic"
    assert inst.topic[0].text == "Suicide Risk Order Set Logic"
    assert inst.type.coding[0].code == "logic-library"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://motivemi.com/artifacts/Library/suiciderisk-orderset-logic"
            }
        ).valueUri
    )
    assert inst.useContext[0].code.code == "age"
    assert (
        inst.useContext[0].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[0].valueCodeableConcept.coding[0].code == "D000328"
    assert inst.useContext[0].valueCodeableConcept.coding[0].display == "Adult"
    assert (
        inst.useContext[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://meshb.nlm.nih.gov"}
        ).valueUri
    )
    assert inst.useContext[1].code.code == "focus"
    assert (
        inst.useContext[1].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[1].valueCodeableConcept.coding[0].code == "87512008"
    assert (
        inst.useContext[1].valueCodeableConcept.coding[0].display
        == "Mild major depression"
    )
    assert (
        inst.useContext[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.useContext[2].code.code == "focus"
    assert (
        inst.useContext[2].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[2].valueCodeableConcept.coding[0].code == "40379007"
    assert (
        inst.useContext[2].valueCodeableConcept.coding[0].display
        == "Major depression, recurrent, mild"
    )
    assert (
        inst.useContext[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.useContext[3].code.code == "focus"
    assert (
        inst.useContext[3].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[3].valueCodeableConcept.coding[0].code == "225444004"
    assert (
        inst.useContext[3].valueCodeableConcept.coding[0].display
        == "At risk for suicide (finding)"
    )
    assert (
        inst.useContext[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.useContext[4].code.code == "user"
    assert (
        inst.useContext[4].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[4].valueCodeableConcept.coding[0].code == "309343006"
    assert inst.useContext[4].valueCodeableConcept.coding[0].display == "Physician"
    assert (
        inst.useContext[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.useContext[5].code.code == "venue"
    assert (
        inst.useContext[5].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[5].valueCodeableConcept.coding[0].code == "440655000"
    assert (
        inst.useContext[5].valueCodeableConcept.coding[0].display
        == "Outpatient environment"
    )
    assert (
        inst.useContext[5].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.version == "1.0.0"


def test_library_9(base_settings):
    """No. 9 tests collection for Library.
    Test File: library-mmi-suiciderisk-orderset-logic.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "library-mmi-suiciderisk-orderset-logic.json"
    )
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_9(inst2)


def impl_library_10(inst):
    assert inst.author[0].name == "Kensaku Kawamoto, MD, PhD, MHS"
    assert inst.author[1].name == "Bryn Rhodes"
    assert inst.author[2].name == "Floyd Eisenberg, MD, MPH"
    assert inst.author[3].name == "Robert McClure, MD, MPH"
    assert inst.content[0].contentType == "text/cql"
    assert (
        inst.content[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "cql/OMTKLogic-0.1.0.cql"}
        ).valueUrl
    )
    assert inst.content[1].contentType == "application/elm+xml"
    assert (
        inst.content[1].url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "elm/OMTKLogic-0.1.0.xml"}
        ).valueUrl
    )
    assert inst.copyright == "© CDC 2016+."
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-05"}
        ).valueDateTime
    )
    assert inst.description == (
        "Opioid Management Terminology Knowledge Base Logic for use "
        "in implementing CDC Opioid Prescribing Guidelines."
    )
    assert inst.experimental is True
    assert inst.id == "omtk-logic"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "OMTKLogic"
    assert inst.jurisdiction[0].coding[0].code == "US"
    assert inst.jurisdiction[0].coding[0].display == "United States of America"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:iso:std:iso:3166"}
        ).valueUri
    )
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.publisher == "Centers for Disease Control and Prevention (CDC)"
    assert (
        inst.relatedArtifact[0].resource
        == "http://example.org/fhir/Library/omtk-modelinfo"
    )
    assert inst.relatedArtifact[0].type == "depends-on"
    assert (
        inst.relatedArtifact[1].display
        == "CDC guideline for prescribing opioids for chronic pain"
    )
    assert (
        inst.relatedArtifact[1].document.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://guidelines.gov/summaries/summary/50153/cdc-guideline-for-prescribing-opioids-for-chronic-pain---united-states-2016#420"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[1].type == "documentation"
    assert (
        inst.relatedArtifact[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://guidelines.gov/summaries/summary/50153/cdc-guideline-for-prescribing-opioids-for-chronic-pain---united-states-2016#420"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[2].display == "MME Conversion Tables"
    assert (
        inst.relatedArtifact[2].document.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://www.cdc.gov/drugoverdose/pdf/calculating_total_daily_dose-a.pdf"
            }
        ).valueUrl
    )
    assert inst.relatedArtifact[2].type == "documentation"
    assert (
        inst.relatedArtifact[2].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://www.cdc.gov/drugoverdose/pdf/calculating_total_daily_dose-a.pdf"
            }
        ).valueUrl
    )
    assert inst.status == "active"
    assert inst.title == "OMTK Logic"
    assert inst.topic[0].text == "Opioid Prescribing"
    assert inst.type.coding[0].code == "logic-library"
    assert inst.type.coding[0].display == "Logic Library"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/library-type"}
        ).valueUri
    )
    assert inst.usage == (
        "This library is used to gather information about an opioid "
        "prescription necessary to offer opioid management guidance "
        "for a patient."
    )
    assert inst.useContext[0].code.code == "focus"
    assert inst.useContext[0].code.display == "Clinical Focus"
    assert (
        inst.useContext[0].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[0].valueCodeableConcept.coding[0].code == "182888003"
    assert (
        inst.useContext[0].valueCodeableConcept.coding[0].display
        == "Medication requested (situation)"
    )
    assert (
        inst.useContext[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.useContext[1].code.code == "focus"
    assert inst.useContext[1].code.display == "Clinical Focus"
    assert (
        inst.useContext[1].code.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/usage-context-type"}
        ).valueUri
    )
    assert inst.useContext[1].valueCodeableConcept.coding[0].code == "82423001"
    assert (
        inst.useContext[1].valueCodeableConcept.coding[0].display
        == "Chronic pain (finding)"
    )
    assert (
        inst.useContext[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.version == "0.1.0"


def test_library_10(base_settings):
    """No. 10 tests collection for Library.
    Test File: library-omtk-logic.json
    """
    filename = base_settings["unittest_data_dir"] / "library-omtk-logic.json"
    inst = library.Library.model_validate_json(filename.read_bytes())
    assert "Library" == inst.get_resource_type()

    impl_library_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Library" == data["resourceType"]

    inst2 = library.Library(**data)
    impl_library_10(inst2)
