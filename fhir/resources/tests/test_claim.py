# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Claim
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import claim
from .conftest import ExternalValidatorModel


def impl_claim_1(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert inst.contained[0].id == "patient-1"
    assert inst.contained[1].id == "coverage-1"
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-10-16T00:00:00-07:00"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "M96.1"
    assert (
        inst.diagnosis[0].diagnosisCodeableConcept.coding[0].display
        == "Postlaminectomy syndrome, not elsewhere classified"
    )
    assert (
        inst.diagnosis[0].diagnosisCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-10-cm"}
        ).valueUri
    )
    assert inst.diagnosis[0].sequence == 1
    assert inst.diagnosis[1].diagnosisCodeableConcept.coding[0].code == "G89.4"
    assert (
        inst.diagnosis[1].diagnosisCodeableConcept.coding[0].display
        == "Chronic pain syndrome"
    )
    assert (
        inst.diagnosis[1].diagnosisCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-10-cm"}
        ).valueUri
    )
    assert inst.diagnosis[1].sequence == 2
    assert inst.diagnosis[2].diagnosisCodeableConcept.coding[0].code == "M53.88"
    assert inst.diagnosis[2].diagnosisCodeableConcept.coding[0].display == (
        "Other specified dorsopathies, sacral and sacrococcygeal " "region"
    )
    assert (
        inst.diagnosis[2].diagnosisCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-10-cm"}
        ).valueUri
    )
    assert inst.diagnosis[2].sequence == 3
    assert inst.diagnosis[3].diagnosisCodeableConcept.coding[0].code == "M47.816"
    assert inst.diagnosis[3].diagnosisCodeableConcept.coding[0].display == (
        "Spondylosis without myelopathy or radiculopathy, lumbar " "region"
    )
    assert (
        inst.diagnosis[3].diagnosisCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-10-cm"}
        ).valueUri
    )
    assert inst.diagnosis[3].sequence == 4
    assert inst.id == "MED-00050"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://CedarArmsMedicalCenter.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "MED-00050"
    assert inst.insurance[0].coverage.reference == "#coverage-1"
    assert inst.insurance[0].focal is True
    assert (
        inst.insurance[0].identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://CedarArmsMedicalCenter.com/claim"}
        ).valueUri
    )
    assert inst.insurance[0].identifier.value == "MED-00050"
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.display == "Humana Inc."
    assert (
        inst.insurer.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bindb.com/bin"}
        ).valueUri
    )
    assert inst.insurer.identifier.value == "123456"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].diagnosisSequence[0] == 2
    assert inst.item[0].diagnosisSequence[1] == 4
    assert inst.item[0].informationSequence[0] == 1
    assert inst.item[0].locationCodeableConcept.coding[0].code == "24"
    assert (
        inst.item[0].locationCodeableConcept.coding[0].display
        == "Ambulatory Surgical Center"
    )
    assert (
        inst.item[0].locationCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://www.cms.gov/medicare/coding/place-of-service-codes/place_of_service_code_set.html"
            }
        ).valueUri
    )
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(12500.0)
    assert inst.item[0].productOrService.coding[0].code == "62264"
    assert (
        inst.item[0].productOrService.coding[0].display
        == "Surgical Procedures on the Spine and Spinal Cord"
    )
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ama-assn.org/go/cpt"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2015-10-13"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(12500.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "#patient-1"
    assert inst.payee.party.reference == "Organization/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert (
        inst.payee.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/payeetype"}
        ).valueUri
    )
    assert inst.priority.coding[0].code == "normal"
    assert inst.provider.reference == "Organization/1"
    assert inst.status == "active"
    assert inst.subType.coding[0].code == "831"
    assert (
        inst.subType.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://www.cms.gov/codes/billtype"}
        ).valueUri
    )
    assert inst.supportingInfo[0].category.coding[0].code == "hospitalized"
    assert (
        inst.supportingInfo[0].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[0].sequence == 1
    assert (
        inst.supportingInfo[0].timingPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-10-05T00:00:00-07:00"}
        ).valueDateTime
    )
    assert (
        inst.supportingInfo[0].timingPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-10-01T00:00:00-07:00"}
        ).valueDateTime
    )
    assert inst.supportingInfo[1].category.coding[0].code == "discharge"
    assert (
        inst.supportingInfo[1].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[1].code.coding[0].code == "01"
    assert (
        inst.supportingInfo[1].code.coding[0].display
        == "Discharge to Home or Self Care"
    )
    assert (
        inst.supportingInfo[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://www.cms.gov/Outreach-and-Education/Medicare-Learning-Network-MLN/MLNMattersArticles/downloads/SE0801.pdf"
            }
        ).valueUri
    )
    assert inst.supportingInfo[1].sequence == 2
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of a CMS 1500 Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.total.currency == "USD"
    assert float(inst.total.value) == float(12500.0)
    assert inst.type.coding[0].code == "institutional"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_1(base_settings):
    """No. 1 tests collection for Claim.
    Test File: claim-example-cms1500-medical.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-cms1500-medical.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_1(inst2)


def impl_claim_2(inst):
    assert (
        inst.accident.date
        == ExternalValidatorModel.model_validate({"valueDate": "2014-07-09"}).valueDate
    )
    assert inst.accident.locationAddress.text == "Grouse Mountain Ski Hill"
    assert inst.accident.type.coding[0].code == "SPT"
    assert inst.accident.type.coding[0].display == "Sporting Accident"
    assert (
        inst.accident.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActIncidentCode"}
        ).valueUri
    )
    assert (
        inst.billablePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert (
        inst.billablePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-15"}
        ).valueDateTime
    )
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].responsible is True
    assert inst.careTeam[0].role.coding[0].code == "primary"
    assert (
        inst.careTeam[0].role.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/claim-careteamrole"}
        ).valueUri
    )
    assert inst.careTeam[0].sequence == 1
    assert inst.careTeam[0].specialty.coding[0].code == "physician"
    assert (
        inst.careTeam[0].specialty.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/provider-qualification"}
        ).valueUri
    )
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosisRelatedGroup.coding[0].code == "400"
    assert inst.diagnosisRelatedGroup.coding[0].display == "Head trauma - concussion"
    assert (
        inst.diagnosisRelatedGroup.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/ex-diagnosisrelatedgroup"
            }
        ).valueUri
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "654456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.diagnosis[0].type[0].coding[0].code == "admitting"
    assert (
        inst.diagnosis[0].type[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-diagnosistype"}
        ).valueUri
    )
    assert (
        inst.enterer.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://jurisdiction.org/facilities/HOSP1234/users"}
        ).valueUri
    )
    assert inst.enterer.identifier.value == "UC1234"
    assert (
        inst.facility.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://jurisdiction.org/facilities"}
        ).valueUri
    )
    assert inst.facility.identifier.value == "HOSP1234"
    assert inst.id == "960151"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyhospital.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "96123451"
    assert inst.insurance[0].businessArrangement == "BA987123"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].preAuthRef[0] == "PA2014G56473"
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(125.0)
    assert inst.item[0].productOrService.coding[0].code == "exam"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-serviceproduct"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(125.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert (
        inst.provider.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://npid.org/providerid"}
        ).valueUri
    )
    assert inst.provider.identifier.value == "NJ12345"
    assert inst.status == "active"
    assert inst.supportingInfo[0].category.coding[0].code == "employmentimpacted"
    assert (
        inst.supportingInfo[0].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[0].sequence == 1
    assert (
        inst.supportingInfo[0].timingPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert (
        inst.supportingInfo[0].timingPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.supportingInfo[1].category.coding[0].code == "hospitalized"
    assert (
        inst.supportingInfo[1].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[1].sequence == 2
    assert (
        inst.supportingInfo[1].timingPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert (
        inst.supportingInfo[1].timingPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-15"}
        ).valueDateTime
    )
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.total.currency == "USD"
    assert float(inst.total.value) == float(125.0)
    assert inst.type.coding[0].code == "institutional"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_2(base_settings):
    """No. 2 tests collection for Claim.
    Test File: claim-example-institutional-rich.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "claim-example-institutional-rich.json"
    )
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_2(inst2)


def impl_claim_3(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "654456"
    assert inst.diagnosis[0].sequence == 1
    assert (
        inst.enterer.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://jurisdiction.org/facilities/HOSP1234/users"}
        ).valueUri
    )
    assert inst.enterer.identifier.value == "UC1234"
    assert (
        inst.facility.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://jurisdiction.org/facilities"}
        ).valueUri
    )
    assert inst.facility.identifier.value == "HOSP1234"
    assert inst.id == "960150"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyhospital.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "9612345"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].encounter[0].reference == "Encounter/example"
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(125.0)
    assert inst.item[0].productOrService.coding[0].code == "exam"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-serviceproduct"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(125.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert (
        inst.procedure[0].date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.procedure[0].procedureCodeableConcept.coding[0].code == "SDI9901"
    assert (
        inst.procedure[0].procedureCodeableConcept.text
        == "Subcutaneous diagnostic implant"
    )
    assert inst.procedure[0].sequence == 1
    assert inst.procedure[0].type[0].coding[0].code == "primary"
    assert inst.procedure[0].udi[0].reference == "Device/example"
    assert inst.provider.reference == "Organization/1"
    assert inst.status == "active"
    assert inst.subType.coding[0].code == "emergency"
    assert (
        inst.subType.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-claimsubtype"}
        ).valueUri
    )
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.total.currency == "USD"
    assert float(inst.total.value) == float(125.0)
    assert inst.type.coding[0].code == "institutional"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_3(base_settings):
    """No. 3 tests collection for Claim.
    Test File: claim-example-institutional.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-institutional.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_3(inst2)


def impl_claim_4(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "123456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.id == "100151"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "12346"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(135.57)
    assert inst.item[0].productOrService.coding[0].code == "1200"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(135.57)
    assert inst.item[1].bodySite[0].site[0].concept.coding[0].code == "21"
    assert (
        inst.item[1].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[1].bodySite[0].subSite[0].coding[0].code == "L"
    assert (
        inst.item[1].bodySite[0].subSite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oralsurfacecodes"}
        ).valueUri
    )
    assert inst.item[1].careTeamSequence[0] == 1
    assert inst.item[1].net.currency == "USD"
    assert float(inst.item[1].net.value) == float(105.0)
    assert inst.item[1].productOrService.coding[0].code == "21211"
    assert (
        inst.item[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[1].sequence == 2
    assert (
        inst.item[1].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[1].unitPrice.currency == "USD"
    assert float(inst.item[1].unitPrice.value) == float(105.0)
    assert inst.item[2].bodySite[0].site[0].concept.coding[0].code == "36"
    assert (
        inst.item[2].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[2].careTeamSequence[0] == 1
    assert float(inst.item[2].detail[0].factor) == float(0.75)
    assert inst.item[2].detail[0].net.currency == "USD"
    assert float(inst.item[2].detail[0].net.value) == float(750.0)
    assert inst.item[2].detail[0].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].detail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[0].sequence == 1
    assert inst.item[2].detail[0].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[0].unitPrice.value) == float(1000.0)
    assert inst.item[2].detail[1].net.currency == "USD"
    assert float(inst.item[2].detail[1].net.value) == float(350.0)
    assert inst.item[2].detail[1].productOrService.coding[0].code == "lab"
    assert (
        inst.item[2].detail[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[1].sequence == 2
    assert inst.item[2].detail[1].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[1].unitPrice.value) == float(350.0)
    assert inst.item[2].net.currency == "USD"
    assert float(inst.item[2].net.value) == float(1100.0)
    assert inst.item[2].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].sequence == 3
    assert (
        inst.item[2].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[2].unitPrice.currency == "USD"
    assert float(inst.item[2].unitPrice.value) == float(1100.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert inst.provider.reference == "Organization/1"
    assert inst.status == "active"
    assert inst.supportingInfo[0].category.coding[0].code == "missingtooth"
    assert (
        inst.supportingInfo[0].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[0].code.coding[0].code == "15"
    assert (
        inst.supportingInfo[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-tooth"}
        ).valueUri
    )
    assert inst.supportingInfo[0].reason.coding[0].code == "e"
    assert (
        inst.supportingInfo[0].reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/missingtoothreason"}
        ).valueUri
    )
    assert inst.supportingInfo[0].sequence == 1
    assert (
        inst.supportingInfo[0].timingDate
        == ExternalValidatorModel.model_validate({"valueDate": "2012-04-07"}).valueDate
    )
    assert inst.supportingInfo[1].category.coding[0].code == "exception"
    assert (
        inst.supportingInfo[1].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[1].code.coding[0].code == "student"
    assert (
        inst.supportingInfo[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-exception"}
        ).valueUri
    )
    assert inst.supportingInfo[1].sequence == 2
    assert inst.supportingInfo[1].valueString == "Happy Valley Community College"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Oral Health Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_4(base_settings):
    """No. 4 tests collection for Claim.
    Test File: claim-example-oral-average.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-oral-average.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_4(inst2)


def impl_claim_5(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert inst.contained[0].id == "device-bridge"
    assert inst.contained[1].id == "referral"
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.id == "100156"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "123466"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].bodySite[0].site[0].concept.coding[0].code == "01"
    assert (
        inst.item[0].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[0].careTeamSequence[0] == 1
    assert float(inst.item[0].factor) == float(0.75)
    assert inst.item[0].informationSequence[0] == 1
    assert inst.item[0].locationCodeableConcept.coding[0].code == "11"
    assert (
        inst.item[0].locationCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-serviceplace"}
        ).valueUri
    )
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(1050.0)
    assert inst.item[0].productOrService.coding[0].code == "67221"
    assert inst.item[0].productOrService.coding[0].display == "Maryland Bridge"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].udi[0].reference == "#device-bridge"
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(1400.0)
    assert inst.item[1].bodySite[0].site[0].concept.coding[0].code == "21"
    assert (
        inst.item[1].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[1].bodySite[0].subSite[0].coding[0].code == "L"
    assert (
        inst.item[1].bodySite[0].subSite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oralsurfacecodes"}
        ).valueUri
    )
    assert inst.item[1].careTeamSequence[0] == 1
    assert inst.item[1].locationCodeableConcept.coding[0].code == "11"
    assert (
        inst.item[1].locationCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-serviceplace"}
        ).valueUri
    )
    assert inst.item[1].net.currency == "USD"
    assert float(inst.item[1].net.value) == float(105.0)
    assert inst.item[1].productOrService.coding[0].code == "21211"
    assert (
        inst.item[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[1].sequence == 2
    assert (
        inst.item[1].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[1].unitPrice.currency == "USD"
    assert float(inst.item[1].unitPrice.value) == float(105.0)
    assert inst.item[2].bodySite[0].site[0].concept.coding[0].code == "24"
    assert (
        inst.item[2].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[2].careTeamSequence[0] == 1
    assert float(inst.item[2].detail[0].factor) == float(0.75)
    assert inst.item[2].detail[0].net.currency == "USD"
    assert float(inst.item[2].detail[0].net.value) == float(750.0)
    assert inst.item[2].detail[0].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].detail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[0].sequence == 1
    assert inst.item[2].detail[0].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[0].unitPrice.value) == float(1000.0)
    assert inst.item[2].detail[1].net.currency == "USD"
    assert float(inst.item[2].detail[1].net.value) == float(350.0)
    assert inst.item[2].detail[1].productOrService.coding[0].code == "lab"
    assert (
        inst.item[2].detail[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[1].sequence == 2
    assert inst.item[2].detail[1].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[1].unitPrice.value) == float(350.0)
    assert inst.item[2].locationCodeableConcept.coding[0].code == "11"
    assert (
        inst.item[2].locationCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/ex-serviceplace"}
        ).valueUri
    )
    assert inst.item[2].net.currency == "USD"
    assert float(inst.item[2].net.value) == float(1100.0)
    assert inst.item[2].procedureSequence[0] == 1
    assert inst.item[2].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].sequence == 3
    assert (
        inst.item[2].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[2].unitPrice.currency == "USD"
    assert float(inst.item[2].unitPrice.value) == float(1100.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.party.reference == "RelatedPerson/peter"
    assert inst.payee.type.coding[0].code == "other"
    assert (
        inst.payee.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/payeetype"}
        ).valueUri
    )
    assert inst.priority.coding[0].code == "normal"
    assert (
        inst.procedure[0].date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-07-04"}
        ).valueDateTime
    )
    assert (
        inst.procedure[0].procedureCodeableConcept.text
        == "Resection of gum to increase exposed tooth."
    )
    assert inst.procedure[0].sequence == 1
    assert inst.provider.reference == "Organization/1"
    assert inst.referral.reference == "#referral"
    assert inst.related[0].claim.reference == "Claim/100151"
    assert inst.related[0].reference.value == "CASE156746B"
    assert inst.related[0].relationship.coding[0].code == "associated"
    assert (
        inst.related[0].relationship.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/ex-relatedclaimrelationship"
            }
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.supportingInfo[0].category.coding[0].code == "prosthesis"
    assert (
        inst.supportingInfo[0].category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/claiminformationcategory"
            }
        ).valueUri
    )
    assert inst.supportingInfo[0].code.coding[0].code == "2"
    assert inst.supportingInfo[0].code.coding[0].display == "Maryland Bridge"
    assert (
        inst.supportingInfo[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-oralprostho"}
        ).valueUri
    )
    assert inst.supportingInfo[0].sequence == 1
    assert (
        inst.supportingInfo[0].timingDate
        == ExternalValidatorModel.model_validate({"valueDate": "2001-04-07"}).valueDate
    )
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Oral Health Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.total.currency == "USD"
    assert float(inst.total.value) == float(2255.0)
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_5(base_settings):
    """No. 5 tests collection for Claim.
    Test File: claim-example-oral-bridge.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-oral-bridge.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_5(inst2)


def impl_claim_6(inst):
    assert (
        inst.careTeam[0].provider.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/providerId"}
        ).valueUri
    )
    assert inst.careTeam[0].provider.identifier.value == "MD98765"
    assert inst.careTeam[0].sequence == 1
    assert inst.contained[0].id == "patient-1"
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "123456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.id == "100155"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "12347"
    assert (
        inst.insurance[0].coverage.reference
        == "http://www.jurisdiction.com/nationalplan/123AB345"
    )
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert (
        inst.insurer.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/insurers"}
        ).valueUri
    )
    assert inst.insurer.identifier.value == "123456"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(135.57)
    assert inst.item[0].productOrService.coding[0].code == "1200"
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(135.57)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "#patient-1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert (
        inst.provider.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/careorganizations"}
        ).valueUri
    )
    assert inst.provider.identifier.value == "HOSP12345"
    assert inst.status == "active"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">This example '
        "assumes a national health care scheme where patients, "
        "providers and organizations have known business "
        "identifiers.</div>"
    )
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_6(base_settings):
    """No. 6 tests collection for Claim.
    Test File: claim-example-oral-contained-identifier.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "claim-example-oral-contained-identifier.json"
    )
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_6(inst2)


def impl_claim_7(inst):
    assert inst.careTeam[0].provider.reference == "#provider-1"
    assert inst.careTeam[0].sequence == 1
    assert inst.contained[0].id == "org-insurer"
    assert inst.contained[1].id == "org-org"
    assert inst.contained[2].id == "provider-1"
    assert inst.contained[3].id == "patient-1"
    assert inst.contained[4].id == "coverage-1"
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "123456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.id == "100152"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "12347"
    assert inst.insurance[0].coverage.reference == "#coverage-1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "#org-insurer"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(135.57)
    assert inst.item[0].productOrService.coding[0].code == "1200"
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(135.57)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "#patient-1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert inst.provider.reference == "#org-org"
    assert inst.status == "active"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Oral Health Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_7(base_settings):
    """No. 7 tests collection for Claim.
    Test File: claim-example-oral-contained.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-oral-contained.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_7(inst2)


def impl_claim_8(inst):
    assert (
        inst.careTeam[0].provider.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/providerId"}
        ).valueUri
    )
    assert inst.careTeam[0].provider.identifier.value == "MD98765"
    assert inst.careTeam[0].sequence == 1
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "123456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.id == "100154"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "12347"
    assert (
        inst.insurance[0].coverage.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/nationalplan"}
        ).valueUri
    )
    assert inst.insurance[0].coverage.identifier.value == "123AB345"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert (
        inst.insurer.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/insurers"}
        ).valueUri
    )
    assert inst.insurer.identifier.value == "123456"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(135.57)
    assert inst.item[0].productOrService.coding[0].code == "1200"
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(135.57)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.patient.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/nationalId"}
        ).valueUri
    )
    assert inst.patient.identifier.value == "123AB345"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert (
        inst.provider.identifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.jurisdiction.com/careorganizations"}
        ).valueUri
    )
    assert inst.provider.identifier.value == "HOSP12345"
    assert inst.status == "active"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">This example '
        "assumes a national health care scheme where patients, "
        "providers and organizations have known business "
        "identifiers.</div>"
    )
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_8(base_settings):
    """No. 8 tests collection for Claim.
    Test File: claim-example-oral-identifier.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-oral-identifier.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_8(inst2)


def impl_claim_9(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-03-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "K07.3"
    assert (
        inst.diagnosis[0].diagnosisCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-10"}
        ).valueUri
    )
    assert inst.diagnosis[0].sequence == 1
    assert inst.fundsReserve.coding[0].code == "provider"
    assert inst.id == "100153"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happyvalley.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "12355"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].detail[0].net.currency == "USD"
    assert float(inst.item[0].detail[0].net.value) == float(1000.0)
    assert inst.item[0].detail[0].productOrService.coding[0].code == "ORTHOEXAM"
    assert (
        inst.item[0].detail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].detail[0].sequence == 1
    assert inst.item[0].detail[0].unitPrice.currency == "USD"
    assert float(inst.item[0].detail[0].unitPrice.value) == float(1000.0)
    assert inst.item[0].detail[1].net.currency == "USD"
    assert float(inst.item[0].detail[1].net.value) == float(1500.0)
    assert inst.item[0].detail[1].productOrService.coding[0].code == "ORTHODIAG"
    assert (
        inst.item[0].detail[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].detail[1].sequence == 2
    assert inst.item[0].detail[1].unitPrice.currency == "USD"
    assert float(inst.item[0].detail[1].unitPrice.value) == float(1500.0)
    assert inst.item[0].detail[2].net.currency == "USD"
    assert float(inst.item[0].detail[2].net.value) == float(500.0)
    assert inst.item[0].detail[2].productOrService.coding[0].code == "ORTHOINITIAL"
    assert (
        inst.item[0].detail[2].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].detail[2].sequence == 3
    assert inst.item[0].detail[2].unitPrice.currency == "USD"
    assert float(inst.item[0].detail[2].unitPrice.value) == float(500.0)
    assert inst.item[0].detail[3].productOrService.coding[0].code == "ORTHOMONTHS"
    assert (
        inst.item[0].detail[3].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert float(inst.item[0].detail[3].quantity.value) == float(24)
    assert inst.item[0].detail[3].sequence == 4
    assert inst.item[0].detail[4].net.currency == "USD"
    assert float(inst.item[0].detail[4].net.value) == float(250.0)
    assert inst.item[0].detail[4].productOrService.coding[0].code == "ORTHOPERIODIC"
    assert (
        inst.item[0].detail[4].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert float(inst.item[0].detail[4].quantity.value) == float(24)
    assert inst.item[0].detail[4].sequence == 5
    assert inst.item[0].detail[4].unitPrice.currency == "USD"
    assert float(inst.item[0].detail[4].unitPrice.value) == float(250.0)
    assert inst.item[0].diagnosisSequence[0] == 1
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(9000.0)
    assert inst.item[0].productOrService.coding[0].code == "ORTHPLAN"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2015-05-16"}).valueDate
    )
    assert inst.item[0].unitPrice.currency == "USD"
    assert float(inst.item[0].unitPrice.value) == float(9000.0)
    assert inst.item[1].bodySite[0].site[0].concept.coding[0].code == "21"
    assert (
        inst.item[1].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[1].bodySite[0].subSite[0].coding[0].code == "L"
    assert (
        inst.item[1].bodySite[0].subSite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oralsurfacecodes"}
        ).valueUri
    )
    assert inst.item[1].careTeamSequence[0] == 1
    assert inst.item[1].net.currency == "USD"
    assert float(inst.item[1].net.value) == float(105.0)
    assert inst.item[1].productOrService.coding[0].code == "21211"
    assert (
        inst.item[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[1].sequence == 2
    assert (
        inst.item[1].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[1].unitPrice.currency == "USD"
    assert float(inst.item[1].unitPrice.value) == float(105.0)
    assert inst.item[2].bodySite[0].site[0].concept.coding[0].code == "36"
    assert (
        inst.item[2].bodySite[0].site[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://fdi.org/fhir/oraltoothcodes"}
        ).valueUri
    )
    assert inst.item[2].careTeamSequence[0] == 1
    assert inst.item[2].detail[0].net.currency == "USD"
    assert float(inst.item[2].detail[0].net.value) == float(750.0)
    assert inst.item[2].detail[0].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].detail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[0].sequence == 1
    assert inst.item[2].detail[0].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[0].unitPrice.value) == float(750.0)
    assert inst.item[2].detail[1].net.currency == "USD"
    assert float(inst.item[2].detail[1].net.value) == float(350.0)
    assert inst.item[2].detail[1].productOrService.coding[0].code == "lab"
    assert (
        inst.item[2].detail[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].detail[1].sequence == 2
    assert inst.item[2].detail[1].unitPrice.currency == "USD"
    assert float(inst.item[2].detail[1].unitPrice.value) == float(350.0)
    assert inst.item[2].net.currency == "USD"
    assert float(inst.item[2].net.value) == float(1100.0)
    assert inst.item[2].productOrService.coding[0].code == "27211"
    assert (
        inst.item[2].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/oralservicecodes"}
        ).valueUri
    )
    assert inst.item[2].sequence == 3
    assert (
        inst.item[2].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.item[2].unitPrice.currency == "USD"
    assert float(inst.item[2].unitPrice.value) == float(1100.0)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "normal"
    assert inst.provider.reference == "Organization/1"
    assert inst.status == "active"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Oral Health Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "oral"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "preauthorization"


def test_claim_9(base_settings):
    """No. 9 tests collection for Claim.
    Test File: claim-example-oral-orthoplan.json
    """
    filename = base_settings["unittest_data_dir"] / "claim-example-oral-orthoplan.json"
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_9(inst2)


def impl_claim_10(inst):
    assert inst.careTeam[0].provider.reference == "Practitioner/example"
    assert inst.careTeam[0].sequence == 1
    assert (
        inst.created
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.diagnosis[0].diagnosisCodeableConcept.coding[0].code == "654456"
    assert inst.diagnosis[0].sequence == 1
    assert inst.id == "760152"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://happypharma.com/claim"}
        ).valueUri
    )
    assert inst.identifier[0].value == "7612345"
    assert inst.insurance[0].coverage.reference == "Coverage/9876B1"
    assert inst.insurance[0].focal is True
    assert inst.insurance[0].sequence == 1
    assert inst.insurer.reference == "Organization/2"
    assert inst.item[0].careTeamSequence[0] == 1
    assert inst.item[0].detail[0].net.currency == "USD"
    assert float(inst.item[0].detail[0].net.value) == float(20.0)
    assert inst.item[0].detail[0].productOrService.coding[0].code == "44001"
    assert (
        inst.item[0].detail[0].productOrService.coding[0].display
        == "Acetaminophen 250mg"
    )
    assert (
        inst.item[0].detail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://localdruglist.org"}
        ).valueUri
    )
    assert inst.item[0].detail[0].quantity.unit == "mg"
    assert float(inst.item[0].detail[0].quantity.value) == float(250)
    assert inst.item[0].detail[0].sequence == 1
    assert inst.item[0].detail[0].subDetail[0].net.currency == "USD"
    assert float(inst.item[0].detail[0].subDetail[0].net.value) == float(20.0)
    assert (
        inst.item[0].detail[0].subDetail[0].productOrService.coding[0].code
        == "drugcost"
    )
    assert (
        inst.item[0].detail[0].subDetail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-pharmaservice"}
        ).valueUri
    )
    assert inst.item[0].detail[0].subDetail[0].sequence == 1
    assert inst.item[0].detail[1].net.currency == "USD"
    assert float(inst.item[0].detail[1].net.value) == float(25.0)
    assert inst.item[0].detail[1].productOrService.coding[0].code == "44035"
    assert (
        inst.item[0].detail[1].productOrService.coding[0].display == "Phenacetin 50mg"
    )
    assert (
        inst.item[0].detail[1].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://localdruglist.org"}
        ).valueUri
    )
    assert inst.item[0].detail[1].quantity.unit == "mg"
    assert float(inst.item[0].detail[1].quantity.value) == float(50)
    assert inst.item[0].detail[1].sequence == 2
    assert inst.item[0].detail[1].subDetail[0].net.currency == "USD"
    assert float(inst.item[0].detail[1].subDetail[0].net.value) == float(25.0)
    assert (
        inst.item[0].detail[1].subDetail[0].productOrService.coding[0].code
        == "drugcost"
    )
    assert (
        inst.item[0].detail[1].subDetail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-pharmaservice"}
        ).valueUri
    )
    assert inst.item[0].detail[1].subDetail[0].sequence == 1
    assert inst.item[0].detail[2].net.currency == "USD"
    assert float(inst.item[0].detail[2].net.value) == float(28.0)
    assert inst.item[0].detail[2].productOrService.coding[0].code == "44057"
    assert inst.item[0].detail[2].productOrService.coding[0].display == "Codeine 25mg"
    assert (
        inst.item[0].detail[2].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://localdruglist.org"}
        ).valueUri
    )
    assert inst.item[0].detail[2].quantity.unit == "mg"
    assert float(inst.item[0].detail[2].quantity.value) == float(25)
    assert inst.item[0].detail[2].sequence == 3
    assert inst.item[0].detail[2].subDetail[0].net.currency == "USD"
    assert float(inst.item[0].detail[2].subDetail[0].net.value) == float(28.0)
    assert (
        inst.item[0].detail[2].subDetail[0].productOrService.coding[0].code
        == "drugcost"
    )
    assert (
        inst.item[0].detail[2].subDetail[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-pharmaservice"}
        ).valueUri
    )
    assert inst.item[0].detail[2].subDetail[0].sequence == 1
    assert inst.item[0].detail[3].net.currency == "USD"
    assert float(inst.item[0].detail[3].net.value) == float(22.0)
    assert inst.item[0].detail[3].productOrService.coding[0].code == "markup"
    assert (
        inst.item[0].detail[3].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-pharmaservice"}
        ).valueUri
    )
    assert inst.item[0].detail[3].sequence == 2
    assert inst.item[0].detail[4].net.currency == "USD"
    assert float(inst.item[0].detail[4].net.value) == float(60.0)
    assert inst.item[0].detail[4].productOrService.coding[0].code == "compoundfee"
    assert (
        inst.item[0].detail[4].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ex-pharmaservice"}
        ).valueUri
    )
    assert inst.item[0].detail[4].sequence == 3
    assert inst.item[0].informationSequence[0] == 1
    assert inst.item[0].informationSequence[1] == 2
    assert inst.item[0].informationSequence[2] == 3
    assert inst.item[0].informationSequence[3] == 4
    assert inst.item[0].net.currency == "USD"
    assert float(inst.item[0].net.value) == float(155.0)
    assert inst.item[0].productOrService.coding[0].code == "compound"
    assert inst.item[0].productOrService.coding[0].display == "Custom compound"
    assert (
        inst.item[0].productOrService.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://localdruglist.org"}
        ).valueUri
    )
    assert inst.item[0].quantity.code == "TAB"
    assert (
        inst.item[0].quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.item[0].quantity.unit == "TAB"
    assert float(inst.item[0].quantity.value) == float(30)
    assert inst.item[0].sequence == 1
    assert (
        inst.item[0].servicedDate
        == ExternalValidatorModel.model_validate({"valueDate": "2014-08-16"}).valueDate
    )
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/1"
    assert inst.payee.type.coding[0].code == "provider"
    assert inst.priority.coding[0].code == "stat"
    assert inst.provider.reference == "Organization/1"
    assert inst.status == "active"
    assert inst.supportingInfo[0].category.coding[0].code == "pharmacyrefill"
    assert inst.supportingInfo[0].code.coding[0].code == "new"
    assert (
        inst.supportingInfo[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/pharmacy-refill"}
        ).valueUri
    )
    assert inst.supportingInfo[0].sequence == 1
    assert inst.supportingInfo[1].category.coding[0].code == "pharmacyinformation"
    assert inst.supportingInfo[1].code.coding[0].code == "refillsremaining"
    assert (
        inst.supportingInfo[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/pharmacy-information"}
        ).valueUri
    )
    assert inst.supportingInfo[1].sequence == 2
    assert float(inst.supportingInfo[1].valueQuantity.value) == float(0)
    assert inst.supportingInfo[2].category.coding[0].code == "pharmacyinformation"
    assert inst.supportingInfo[2].code.coding[0].code == "dayssupply"
    assert (
        inst.supportingInfo[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/pharmacy-information"}
        ).valueUri
    )
    assert inst.supportingInfo[2].sequence == 3
    assert float(inst.supportingInfo[2].valueQuantity.value) == float(10)
    assert inst.supportingInfo[3].category.coding[0].code == "pharmacy"
    assert inst.supportingInfo[3].code.coding[0].code == "capsule"
    assert (
        inst.supportingInfo[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/pharmacy-form"}
        ).valueUri
    )
    assert inst.supportingInfo[3].sequence == 4
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">A human-readable'
        " rendering of the Pharmacy Claim</div>"
    )
    assert inst.text.status == "generated"
    assert inst.total.currency == "USD"
    assert float(inst.total.value) == float(155.0)
    assert inst.type.coding[0].code == "pharmacy"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/claim-type"}
        ).valueUri
    )
    assert inst.use == "claim"


def test_claim_10(base_settings):
    """No. 10 tests collection for Claim.
    Test File: claim-example-pharmacy-compound.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "claim-example-pharmacy-compound.json"
    )
    inst = claim.Claim.model_validate_json(filename.read_bytes())
    assert "Claim" == inst.get_resource_type()

    impl_claim_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Claim" == data["resourceType"]

    inst2 = claim.Claim(**data)
    impl_claim_10(inst2)
