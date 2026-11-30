# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/MedicationDispense
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import medicationdispense
from .conftest import ExternalValidatorModel


def impl_medicationdispense_1(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0318"
    assert inst.contained[0].id == "med0301"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(3)
    assert inst.destination.reference == "Location/ph"
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "mg"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "mg"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        500
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].method.coding[0].code == "420620005"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Push - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "255560000"
    assert inst.dosageInstruction[0].route.coding[0].display == "Intravenous"
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == "500mg IV q6h x 3 days"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(6)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.id == "meddisp0301"
    assert inst.location.display == "Pharmacy"
    assert inst.location.reference == "Location/ukp"
    assert inst.medicationReference.display == "Vancomycin Hydrochloride"
    assert inst.medicationReference.reference == "#med0301"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "733026001"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info.sct"}
        ).valueUri
    )
    assert inst.quantity.unit == "Vial"
    assert float(inst.quantity.value) == float(12)
    assert inst.receiver[0].display == "Donald Duck"
    assert inst.receiver[0].reference == "Patient/pat1"
    assert inst.status == "in-progress"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.supportingInformation[0].reference == "Condition/f203"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "EM"
    assert inst.type.coding[0].display == "Emergency Supply"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_1(base_settings):
    """No. 1 tests collection for MedicationDispense.
    Test File: medicationdispense0301.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0301.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_1(inst2)


def impl_medicationdispense_2(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0321"
    assert inst.contained[0].id == "med0360"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(30)
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].text
        == "Check sugar level before taking Novolog"
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "U"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "U"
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
    assert inst.dosageInstruction[0].text == "Before Breakfast"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].text
        == "Check sugar level before taking Novolog"
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.code == "U"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.unit == "U"
    assert float(inst.dosageInstruction[1].doseAndRate[0].doseQuantity.value) == float(
        15
    )
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].sequence == 1
    assert inst.dosageInstruction[1].text == "15 units before lunch"
    assert inst.dosageInstruction[1].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[1].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[1].timing.repeat.periodUnit == "d"
    assert (
        inst.dosageInstruction[2].additionalInstruction[0].text
        == "Check sugar level before taking Novolog"
    )
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.code == "U"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.unit == "U"
    assert float(inst.dosageInstruction[2].doseAndRate[0].doseQuantity.value) == float(
        20
    )
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].code == "ordered"
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].display == "Ordered"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].sequence == 1
    assert inst.dosageInstruction[2].text == "20 units before dinner"
    assert inst.dosageInstruction[2].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[2].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[2].timing.repeat.periodUnit == "d"
    assert inst.id == "meddisp0302"
    assert inst.medicationReference.display == "Novolog 100u/ml"
    assert inst.medicationReference.reference == "#med0360"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.performer[0].function.coding[0].code == "finalchecker"
    assert inst.performer[0].function.coding[0].display == "Final Checker"
    assert (
        inst.performer[0].function.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/medicationdispense-performer-function"
            }
        ).valueUri
    )
    assert inst.quantity.code == "ml"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.quantity.value) == float(10)
    assert inst.status == "in-progress"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "RFP"
    assert inst.type.coding[0].display == "Refill - Part Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T16:20:00Z"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_2(base_settings):
    """No. 2 tests collection for MedicationDispense.
    Test File: medicationdispense0302.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0302.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_2(inst2)


def impl_medicationdispense_3(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0310"
    assert inst.category.coding[0].code == "outpatient"
    assert inst.category.coding[0].display == "Outpatient"
    assert (
        inst.category.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/medicationdispense-category"
            }
        ).valueUri
    )
    assert inst.contained[0].id == "med0310"
    assert inst.context.reference == "Encounter/f001"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(10)
    assert inst.detectedIssue[0].reference == "DetectedIssue/allergy"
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
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].code == "297217002"
    )
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].display
        == "Rib Pain (finding)"
    )
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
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
        == "one to two tablets every 4-6 hours as needed for rib pain"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(4)
    assert float(inst.dosageInstruction[0].timing.repeat.periodMax) == float(6)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.id == "meddisp0303"
    assert inst.medicationReference.reference == "#med0310"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.partOf[0].reference == "Procedure/biopsy"
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "TAB"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.quantity.value) == float(30)
    assert inst.status == "on-hold"
    assert inst.statusReasonReference.reference == "DetectedIssue/allergy"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "EM"
    assert inst.type.coding[0].display == "Emergency Supply"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-04-15T07:14:00+05:00"}
        ).valueDateTime
    )


def test_medicationdispense_3(base_settings):
    """No. 3 tests collection for MedicationDispense.
    Test File: medicationdispense0303.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0303.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_3(inst2)


def impl_medicationdispense_4(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0319"
    assert inst.contained[0].id == "med0302"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(1)
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "g"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        4.5
    )
    assert inst.dosageInstruction[0].doseAndRate[0].rateRatio.denominator.code == "min"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].rateRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(
        inst.dosageInstruction[0].doseAndRate[0].rateRatio.denominator.value
    ) == float(1)
    assert inst.dosageInstruction[0].doseAndRate[0].rateRatio.numerator.code == "ml"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].rateRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(
        inst.dosageInstruction[0].doseAndRate[0].rateRatio.numerator.value
    ) == float(8)
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Calculated"
    )
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "47625008"
    assert (
        inst.dosageInstruction[0].route.coding[0].display
        == "IV intravascular route that begins within a vein)"
    )
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].site.coding[0].code == "255560000"
    assert (
        inst.dosageInstruction[0].site.coding[0].display
        == "Intravenous route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].site.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].text == (
        "4.5 grams in D5W 250 ml. IV every 6 hours. Infuse over 30 " "min at 8L/min"
    )
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(6)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "h"
    assert inst.id == "meddisp0304"
    assert (
        inst.medicationReference.display
        == "Zosyn (piperacillin/tazobactam) 4.5gm injection"
    )
    assert inst.medicationReference.reference == "#med0302"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "mL"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.quantity.value) == float(250)
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "FF"
    assert inst.type.coding[0].display == "First Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-06-26T07:13:00+05:00"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-06-25T07:13:00+05:00"}
        ).valueDateTime
    )


def test_medicationdispense_4(base_settings):
    """No. 4 tests collection for MedicationDispense.
    Test File: medicationdispense0304.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0304.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_4(inst2)


def impl_medicationdispense_5(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0303"
    assert inst.contained[0].id == "med0311"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(21)
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].code == "311504000"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].coding[0].display
        == "With or after Food"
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
        4
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Calculated"
    )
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
            {"valueDateTime": "2015-01-20"}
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
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].coding[0].code == "311504000"
    )
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].coding[0].display
        == "With or after Food"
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
        2
    )
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].display == "Calculated"
    )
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
            {"valueDateTime": "2015-01-30"}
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
    assert (
        inst.dosageInstruction[2].additionalInstruction[0].coding[0].code == "311504000"
    )
    assert (
        inst.dosageInstruction[2].additionalInstruction[0].coding[0].display
        == "With or after Food"
    )
    assert (
        inst.dosageInstruction[2].additionalInstruction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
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
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].type.coding[0].display == "Calculated"
    )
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
        == "Take 1 tablets daily for 7 days starting January 31, 2015"
    )
    assert (
        inst.dosageInstruction[2].timing.repeat.boundsPeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-02-06"}
        ).valueDateTime
    )
    assert (
        inst.dosageInstruction[2].timing.repeat.boundsPeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-31"}
        ).valueDateTime
    )
    assert inst.dosageInstruction[2].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[2].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[2].timing.repeat.periodUnit == "d"
    assert inst.id == "meddisp0305"
    assert inst.medicationReference.display == "Prednisone"
    assert inst.medicationReference.reference == "#med0311"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "TAB"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.quantity.unit == "TAB"
    assert float(inst.quantity.value) == float(49)
    assert inst.status == "entered-in-error"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "FF"
    assert inst.type.coding[0].display == "First Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T16:20:00Z"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_5(base_settings):
    """No. 5 tests collection for MedicationDispense.
    Test File: medicationdispense0305.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0305.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_5(inst2)


def impl_medicationdispense_6(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0317"
    assert inst.contained[0].id == "med0303"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(7)
    assert (
        inst.dosageInstruction[0].additionalInstruction[0].text
        == "Rapidly increase dose until tolerated"
    )
    assert (
        inst.dosageInstruction[0].additionalInstruction[1].text
        == "Administer on alternate days"
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "mg"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "mg"
    assert float(inst.dosageInstruction[0].doseAndRate[0].doseQuantity.value) == float(
        3
    )
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Calculated"
    )
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].method.coding[0].code == "422145002"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Inject - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "47625008"
    assert (
        inst.dosageInstruction[0].route.coding[0].display
        == "Intravenous route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == (
        "Rapid daily-dose escalation, until tolerated, from 3 mg/d, "
        "and then 10 mg/d, to the recommended maintenance dose of 30 "
        "mg IV over 120 min, 3 times per wk on alternate days for up "
        "to 12 wk"
    )
    assert float(inst.dosageInstruction[0].timing.repeat.duration) == float(12)
    assert inst.dosageInstruction[0].timing.repeat.durationUnit == "wk"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 3
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "wk"
    assert (
        inst.dosageInstruction[1].additionalInstruction[0].text
        == "Rapidly increase dose until tolerated"
    )
    assert (
        inst.dosageInstruction[1].additionalInstruction[1].text
        == "Administer on alternate days"
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.code == "mg"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].doseAndRate[0].doseQuantity.unit == "mg"
    assert float(inst.dosageInstruction[1].doseAndRate[0].doseQuantity.value) == float(
        10
    )
    assert inst.dosageInstruction[1].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].display == "Calculated"
    )
    assert (
        inst.dosageInstruction[1].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].method.coding[0].code == "422145002"
    assert (
        inst.dosageInstruction[1].method.coding[0].display
        == "Inject - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[1].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].route.coding[0].code == "47625008"
    assert (
        inst.dosageInstruction[1].route.coding[0].display
        == "Intravenous route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[1].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[1].sequence == 2
    assert inst.dosageInstruction[1].text == (
        "Rapid daily-dose escalation, until tolerated, from 3 mg/d, "
        "and then 10 mg/d, to the recommended maintenance dose of 30 "
        "mg IV over 120 min, 3 times per wk on alternate days for up "
        "to 12 wk"
    )
    assert float(inst.dosageInstruction[1].timing.repeat.duration) == float(12)
    assert inst.dosageInstruction[1].timing.repeat.durationUnit == "wk"
    assert inst.dosageInstruction[1].timing.repeat.frequency == 3
    assert float(inst.dosageInstruction[1].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[1].timing.repeat.periodUnit == "wk"
    assert (
        inst.dosageInstruction[2].additionalInstruction[0].text
        == "Rapidly increase dose until tolerated"
    )
    assert (
        inst.dosageInstruction[2].additionalInstruction[1].text
        == "Administer on alternate days"
    )
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.code == "mg"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].doseAndRate[0].doseQuantity.unit == "mg"
    assert float(inst.dosageInstruction[2].doseAndRate[0].doseQuantity.value) == float(
        30
    )
    assert inst.dosageInstruction[2].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[2].doseAndRate[0].type.coding[0].display == "Calculated"
    )
    assert (
        inst.dosageInstruction[2].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].method.coding[0].code == "422145002"
    assert (
        inst.dosageInstruction[2].method.coding[0].display
        == "Inject - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[2].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].route.coding[0].code == "47625008"
    assert (
        inst.dosageInstruction[2].route.coding[0].display
        == "Intravenous route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[2].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[2].sequence == 3
    assert inst.dosageInstruction[2].text == (
        "Rapid daily-dose escalation, until tolerated, from 3 mg/d, "
        "and then 10 mg/d, to the recommended maintenance dose of 30 "
        "mg IV over 120 min, 3 times per wk on alternate days for up "
        "to 12 wk"
    )
    assert float(inst.dosageInstruction[2].timing.repeat.duration) == float(12)
    assert inst.dosageInstruction[2].timing.repeat.durationUnit == "wk"
    assert inst.dosageInstruction[2].timing.repeat.frequency == 3
    assert float(inst.dosageInstruction[2].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[2].timing.repeat.periodUnit == "wk"
    assert inst.id == "meddisp0306"
    assert inst.medicationReference.display == "Alemtuzumab 10mg/ml (Lemtrada)"
    assert inst.medicationReference.reference == "#med0303"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "415818006"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert float(inst.quantity.value) == float(5)
    assert inst.status == "in-progress"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "DF"
    assert inst.type.coding[0].display == "Daily Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_6(base_settings):
    """No. 6 tests collection for MedicationDispense.
    Test File: medicationdispense0306.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0306.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_6(inst2)


def impl_medicationdispense_7(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0306"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(30)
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
    assert inst.dosageInstruction[0].doseAndRate[0].type.coding[0].code == "calculated"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].display == "Calculated"
    )
    assert (
        inst.dosageInstruction[0].doseAndRate[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/dose-rate-type"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == "Take 3 tablets (6mg) once daily"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 1
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.id == "meddisp0307"
    assert inst.medicationCodeableConcept.coding[0].code == "76388-713-25"
    assert (
        inst.medicationCodeableConcept.coding[0].display
        == "Myleran 2mg tablet, film coated"
    )
    assert (
        inst.medicationCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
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
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "TAB"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.quantity.value) == float(90)
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "RFP"
    assert inst.type.coding[0].display == "Refill - Part Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T16:20:00Z"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_7(base_settings):
    """No. 7 tests collection for MedicationDispense.
    Test File: medicationdispense0307.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0307.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_7(inst2)


def impl_medicationdispense_8(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0330"
    assert inst.contained[0].id == "med0305"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(30)
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.code == "OPDROP"
    assert (
        inst.dosageInstruction[0].doseAndRate[0].doseQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].doseAndRate[0].doseQuantity.unit == "OPDROP"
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
    assert inst.dosageInstruction[0].method.coding[0].code == "421538008"
    assert (
        inst.dosageInstruction[0].method.coding[0].display
        == "Instill - dosing instruction imperative (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].route.coding[0].code == "54485002"
    assert (
        inst.dosageInstruction[0].route.coding[0].display
        == "Ophthalmic route (qualifier value)"
    )
    assert (
        inst.dosageInstruction[0].route.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.dosageInstruction[0].sequence == 1
    assert inst.dosageInstruction[0].text == "Instil one drop in each eye twice daily"
    assert inst.dosageInstruction[0].timing.repeat.frequency == 2
    assert float(inst.dosageInstruction[0].timing.repeat.period) == float(1)
    assert inst.dosageInstruction[0].timing.repeat.periodUnit == "d"
    assert inst.id == "meddisp0308"
    assert inst.medicationReference.display == "Timoptic 5mg/ml solution"
    assert inst.medicationReference.reference == "#med0305"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "mL"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.quantity.unit == "mL"
    assert float(inst.quantity.value) == float(10)
    assert inst.status == "completed"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "RFP"
    assert inst.type.coding[0].display == "Refill - Part Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-06-26T07:13:00+05:00"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-06-25T07:13:00+05:00"}
        ).valueDateTime
    )


def test_medicationdispense_8(base_settings):
    """No. 8 tests collection for MedicationDispense.
    Test File: medicationdispense0308.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0308.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_8(inst2)


def impl_medicationdispense_9(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0319"
    assert inst.contained[0].id == "med0312"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(10)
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
    assert inst.id == "meddisp0309"
    assert (
        inst.medicationReference.display
        == "Nystatin 100,000 units/ml oral suspension (product)"
    )
    assert inst.medicationReference.reference == "#med0312"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "ml"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.quantity.unit == "ml"
    assert float(inst.quantity.value) == float(10)
    assert inst.status == "entered-in-error"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "FF"
    assert inst.type.coding[0].display == "First Fill"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenHandedOver
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-01-15"}
        ).valueDateTime
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15"}
        ).valueDateTime
    )


def test_medicationdispense_9(base_settings):
    """No. 9 tests collection for MedicationDispense.
    Test File: medicationdispense0309.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0309.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_9(inst2)


def impl_medicationdispense_10(inst):
    assert inst.authorizingPrescription[0].reference == "MedicationRequest/medrx0307"
    assert inst.contained[0].id == "med0308"
    assert inst.daysSupply.code == "d"
    assert (
        inst.daysSupply.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.daysSupply.unit == "Day"
    assert float(inst.daysSupply.value) == float(30)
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
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].code == "203082005"
    )
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].display
        == "Fibromyalgia (disorder)"
    )
    assert (
        inst.dosageInstruction[0].asNeededCodeableConcept.coding[0].system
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
    assert inst.id == "meddisp0310"
    assert inst.medicationReference.display == "Percocet"
    assert inst.medicationReference.reference == "#med0308"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.reference == "Practitioner/f006"
    assert inst.quantity.code == "TAB"
    assert (
        inst.quantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert inst.quantity.unit == "TAB"
    assert float(inst.quantity.value) == float(30)
    assert inst.status == "in-progress"
    assert inst.subject.display == "Donald Duck"
    assert inst.subject.reference == "Patient/pat1"
    assert inst.text.status == "generated"
    assert inst.type.coding[0].code == "EM"
    assert inst.type.coding[0].display == "Emergency Supply"
    assert (
        inst.type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActCode"}
        ).valueUri
    )
    assert (
        inst.whenPrepared
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-01-15T10:20:00Z"}
        ).valueDateTime
    )


def test_medicationdispense_10(base_settings):
    """No. 10 tests collection for MedicationDispense.
    Test File: medicationdispense0310.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationdispense0310.json"
    inst = medicationdispense.MedicationDispense.model_validate_json(
        filename.read_bytes()
    )
    assert "MedicationDispense" == inst.get_resource_type()

    impl_medicationdispense_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MedicationDispense" == data["resourceType"]

    inst2 = medicationdispense.MedicationDispense(**data)
    impl_medicationdispense_10(inst2)
