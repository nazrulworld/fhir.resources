# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/MedicationRequest
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import medicationrequest
from .conftest import ExternalValidatorModel


def impl_medicationrequest_1(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.category[0].coding[0].code == "inpatient"
    assert inst.category[0].coding[0].display == "Inpatient"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/medicationrequest-admin-location"
            }
        ).valueUri
    )
    assert inst.contained[0].id == "med0310"
    assert inst.contained[1].id == "signature"
    assert (
        inst.dispenseRequest.dispenser.reference
        == "Organization/2.16.840.1.113883.19.5"
    )
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(10)
    assert inst.dispenseRequest.numberOfRepeatsAllowed == 0
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(30)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "418914006"
    )
    assert inst.dosageInstruction[0].additionalInstruction[0].coding[0].display == (
        "Warning. May cause drowsiness. If affected do not drive or "
        "operate machinery. Avoid alcoholic drink (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].code == "297217002"
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].display
        == "Rib Pain (finding)"
    )
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.high.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseRange.high.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.high.unit == "TAB"
    assert float(
        inst.dosageInstruction[0].doseAndRate[0].doseRange.high.value
    ) == float(2)
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.low.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseRange.low.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.low.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseRange.low.value) == float(
        1
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].method.coding[0].code == "421521009"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Swallow - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].patientInstruction == (
        "Take one to two tablets every four to six hours as needed " "for rib pain"
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert (
        inst.dosageInstruction[0].text
        == "one to two tablets every 4-6 hours as needed for rib pain"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(4)
    assert float(inst.dosageInstruction[0].timing.repeat.periodMax) == float(6)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f201"
    assert inst.eventHistory[0].display == "Author's Signature"
    assert inst.eventHistory[0].reference == "#signature"
    assert inst.id == "medrx0301"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.insurance[0].reference == "Coverage/9876B1"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0310"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == "Patient told to take with food"
    assert inst.performerType.coding[0].code == "26369006"
    assert inst.performerType.coding[0].display == "Public Health Nurse"
    assert (
        inst.performerType.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.performer[0].display == "Carla Espinosa"
    assert inst.performer[0].reference == "Practitioner/f204"
    assert inst.reason[0].concept.coding[0].code == "297217002"
    assert inst.reason[0].concept.coding[0].display == "Rib Pain (finding)"
    assert (
        inst.reason[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "completed"
    assert inst.statusReason.coding[0].code == "altchoice"
    assert inst.statusReason.coding[0].display == "Try another treatment first"
    assert (
        inst.statusReason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/medicationrequest-status-reason"
            }
        ).valueUri
    )
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedBoolean is True
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.supportingInformation[0].reference == "Procedure/biopsy"
    assert inst.text.status == "generated"


def test_medicationrequest_1(base_settings):
    """No. 1 tests collection for MedicationRequest.
    Test File: medicationrequest0301.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0301.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_1(inst2)


def impl_medicationrequest_2(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0320"
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(5)
    assert inst.dispenseRequest.numberOfRepeatsAllowed == 1
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(6)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "311504000"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].display
        == "With or after food"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        2
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].method.coding[0].code == "421521009"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Swallow - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == "Two tablets at once"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].coding[0].code == "311504000"
    )
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].coding[0].display
        == "With or after food"
    )
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[1].doseAndRate[0].doseQuantity.value) == float(
        1
    )
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[1].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[1].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].sequence == 2
    assert inst.dosageInstruction[1].text == "One tablet daily for 4 days"
    assert inst.dosageInstruction[1].timing.repeat.boundsDuration.code == "d"
    assert (
        inst.dosageInstruction[1].timing.repeat.boundsDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].timing.repeat.boundsDuration.unit == "days"
    assert float(inst.dosageInstruction[1].timing.repeat.boundsDuration.value) == float(
        4
    )
    assert inst.dosageInstruction[1].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[1].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[1].timing.repeat.periodUnit == "d"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0302"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0320"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == "Patient told to take with food"
    assert inst.reason[0].concept.coding[0].code == "11840006"
    assert inst.reason[0].concept.coding[0].display == "Traveller's Diarrhea (disorder)"
    assert (
        inst.reason[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "active"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedBoolean is True
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.supportingInformation[0].reference == "Coverage/SP1234"
    assert inst.text.status == "generated"


def test_medicationrequest_2(base_settings):
    """No. 2 tests collection for MedicationRequest.
    Test File: medicationrequest0302.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0302.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_2(inst2)


def impl_medicationrequest_3(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.basedOn[0].reference == "CarePlan/gpvisit"
    assert inst.contained[0].id == "med0311"
    assert inst.dispenseRequest.dispenser.reference == "Organization/f001"
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(21)
    assert inst.dispenseRequest.numberOfRepeatsAllowed == 1
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(51)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        4
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].method.coding[0].code == "421521009"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Swallow - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert (
        inst.dosageInstruction[0].text
        == "Take 4 tablets daily for 7 days starting January 16, 2015"
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-22"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-16"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[1].doseAndRate[0].doseQuantity.value) == float(
        2
    )
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].method.coding[0].code == "421521009"
    assert (
        inst.dosageInstruction[1].method.coding[0].display
        == "Swallow - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[1].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[1].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[1].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].sequence == 2
    assert (
        inst.dosageInstruction[1].text
        == "Take 2 tablets daily for 7 days starting January 23, 2015"
    )
    assert (
        inst.dosageInstruction[1].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-29"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[1].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-23"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[1].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[1].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[1].timing.repeat.periodUnit == "d"
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[2].doseAndRate[0].doseQuantity.value) == float(
        1
    )
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].method.coding[0].code == "421521009"
    assert (
        inst.dosageInstruction[2].method.coding[0].display
        == "Swallow - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[2].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[2].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[2].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].sequence == 3
    assert (
        inst.dosageInstruction[2].text
        == "Take 1 tablets daily for 7 days starting January 30, 2015"
    )
    assert (
        inst.dosageInstruction[2].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-02-05"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[2].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-30"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[2].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[2].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[2].timing.repeat.periodUnit == "d"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert (
        inst.groupIdentifier.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.groupIdentifier.use == "official"
    assert inst.groupIdentifier.value == "983939393"
    assert inst.id == "medrx0303"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0311"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == "Patient told to take with food"
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "active"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedCodeableConcept.coding[0].code == "TB"
    assert (
        inst.substitution.allowedCodeableConcept.coding[0].display
        == "Therapeutic Brand"
    )
    assert (
        inst.substitution.allowedCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/v3-substanceAdminSubstitution"
            }
        ).valueUri
    )
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medicationrequest_3(base_settings):
    """No. 3 tests collection for MedicationRequest.
    Test File: medicationrequest0303.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0303.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_3(inst2)


def impl_medicationrequest_4(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0312"
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(10)
    assert inst.dispenseRequest.numberOfRepeatsAllowed == 3
    assert inst.dispenseRequest.quantity.code == "ml"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "ml"
    assert float(inst.dispenseRequest.quantity.value) == float(10)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "DROP"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "drop"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        10
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == (
        "10 drops four times daily - apply in mouth using cotton swab" " or finger"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 4
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.id == "medrx0304"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.display == "Nystatin 100,000 u/ml oral suspension"
    assert inst.medication.reference.reference == "#med0312"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"


def test_medicationrequest_4(base_settings):
    """No. 4 tests collection for MedicationRequest.
    Test File: medicationrequest0304.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0304.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_4(inst2)


def impl_medicationrequest_5(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0314"
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(10)
    assert inst.dispenseRequest.numberOfRepeatsAllowed == 1
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(30)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "418914006"
    )
    assert inst.dosageInstruction[0].additionalInstruction[0].coding[0].display == (
        "Warning. May cause drowsiness. If affected do not drive or "
        "operate machinery. Avoid alcoholic drink (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].code == "266599000"
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].display
        == "Dysmenorrhea (disorder)"
    )
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        1
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].maxDosePerAdministration.code == "mg"
    assert (
        inst.dosageInstruction[0].maxDosePerAdministration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].maxDosePerAdministration.unit == "mg"
    assert float(inst.dosageInstruction[0].maxDosePerAdministration.value) == float(4)
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == (
        "0.25mg PO every 6-12 hours as needed for menses from Jan "
        "15-20, 2015.  Do not exceed more than 4mg per day"
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-20"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(6)
    assert float(inst.dosageInstruction[0].timing.repeat.periodMax) == float(12)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0305"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0314"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedBoolean is True
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medicationrequest_5(base_settings):
    """No. 5 tests collection for MedicationRequest.
    Test File: medicationrequest0305.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0305.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_5(inst2)


def impl_medicationrequest_6(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0304"
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "mg"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "mg"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        6
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert (
        inst.dosageInstruction[0].route.coding[0].display
        == "Oral route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == (
        "6 mg PO daily for remission induction; adjust dosage to "
        "white blood cell (WBC) count.  With hold treatment if WBC is"
        " less than 15,000/µL; resume when WBC is greater than "
        "50,000/µL"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.id == "medrx0306"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.display == "Myleran 2mg tablet"
    assert inst.medication.reference.reference == "#med0304"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.reason[0].concept.coding[0].code == "92818009"
    assert (
        inst.reason[0].concept.coding[0].display
        == "Chronic myeloid Leukemia (disorder)"
    )
    assert (
        inst.reason[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "active"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"


def test_medicationrequest_6(base_settings):
    """No. 6 tests collection for MedicationRequest.
    Test File: medicationrequest0306.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0306.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_6(inst2)


def impl_medicationrequest_7(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0308"
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(10)
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(30)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "418914006"
    )
    assert inst.dosageInstruction[0].additionalInstruction[0].coding[0].display == (
        "Warning. May cause drowsiness. If affected do not drive or "
        "operate machinery. Avoid alcoholic drink (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].code == "203082005"
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].display
        == "Fibromyalgia (disorder)"
    )
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        1
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert (
        inst.dosageInstruction[0].text == "1 tablet every four hours as needed for pain"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(4)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0307"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0308"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedBoolean is True
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medicationrequest_7(base_settings):
    """No. 7 tests collection for MedicationRequest.
    Test File: medicationrequest0307.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0307.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_7(inst2)


def impl_medicationrequest_8(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.dispenseRequest.expectedSupplyDuration.code == "d"
    assert (
        inst.dispenseRequest.expectedSupplyDuration.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dispenseRequest.expectedSupplyDuration.unit == "days"
    assert float(inst.dispenseRequest.expectedSupplyDuration.value) == float(10)
    assert inst.dispenseRequest.quantity.code == "TAB"
    assert (
        inst.dispenseRequest.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dispenseRequest.quantity.unit == "TAB"
    assert float(inst.dispenseRequest.quantity.value) == float(30)
    assert (
        inst.dispenseRequest.validityPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dispenseRequest.validityPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "418914006"
    )
    assert inst.dosageInstruction[0].additionalInstruction[0].coding[0].display == (
        "Warning. May cause drowsiness. If affected do not drive or "
        "operate machinery. Avoid alcoholic drink (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].code == "203082005"
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].display
        == "Fibromyalgia (disorder)"
    )
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        1
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert (
        inst.dosageInstruction[0].text == "1 tablet every four hours as needed for pain"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(4)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0308"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.concept.coding[0].code == "856907"
    assert inst.medication.concept.coding[0].display == "Vicodin 5/500 Oral Tablet"
    assert (
        inst.medication.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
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
    assert inst.recorder.display == "Carla Espinoza"
    assert inst.recorder.reference == "Practitioner/f204"
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.substitution.allowedBoolean is False
    assert inst.substitution.reason.coding[0].code == "FP"
    assert inst.substitution.reason.coding[0].display == "formulary policy"
    assert (
        inst.substitution.reason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medicationrequest_8(base_settings):
    """No. 8 tests collection for MedicationRequest.
    Test File: medicationrequest0308.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0308.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_8(inst2)


def impl_medicationrequest_9(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0321"
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "mg/m2"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "mg/m2"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        1000
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert (
        inst.dosageInstruction[0].text
        == "1000 mg/m2 orally twice daily from days 1-14 of cycle"
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-02-04"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[0].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-22"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(2)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0309"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0321"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "active"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"


def test_medicationrequest_9(base_settings):
    """No. 9 tests collection for MedicationRequest.
    Test File: medicationrequest0309.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0309.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_9(inst2)


def impl_medicationrequest_10(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )
    assert inst.contained[0].id == "med0309"
    assert inst.dosageInstruction[0].additionalInstruction[0].text == "Take at bedtime"
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].code == "32914008"
    assert inst.dosageInstruction[0].asNeededFor[0].coding[0].display == "Restless Legs"
    assert (
        inst.dosageInstruction[0].asNeededFor[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.high.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseRange.high.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.high.unit == "TAB"
    assert float(
        inst.dosageInstruction[0].doseAndRate[0].doseRange.high.value
    ) == float(2)
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.low.code == "TAB"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseRange.low.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseRange.low.unit == "TAB"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseRange.low.value) == float(
        1
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "26643006"
    assert inst.dosageInstruction[0].route.coding[0].display == "Oral Route"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == (
        "Take 1-2 tablets once daily at bedtime as needed for " "restless legs"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.encounter.display == "encounter who leads to this prescription"
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.id == "medrx0310"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.bmc.nl/portal/prescriptions"}
        ).valueUri
    )
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "12345689"
    assert inst.intent == "order"
    assert inst.medication.reference.reference == "#med0309"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.requester.display == "Patrick Pump"
    assert inst.requester.reference == "Practitioner/f007"
    assert inst.status == "active"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"


def test_medicationrequest_10(base_settings):
    """No. 10 tests collection for MedicationRequest.
    Test File: medicationrequest0310.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationrequest0310.json"
    inst = medicationrequest.MedicationRequest.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationRequest" == inst.get_resource_type()

    impl_medicationrequest_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationRequest" == data["resourceType"]

    inst2 = medicationrequest.MedicationRequest(**data)
    impl_medicationrequest_10(inst2)
