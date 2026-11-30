# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Observation
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import observation
from .conftest import ExternalValidatorModel


def impl_observation_1(inst):
    assert inst.category[0].coding[0].code == "laboratory"
    assert inst.category[0].coding[0].display == "Laboratory"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "FZ811"
    assert inst.code.coding[0].display == "연속혈당측정검사"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://hira.or.kr/CodeSystem/lab-result-code"}
        ).valueUri
    )
    assert inst.code.text == "연속혈당측정검사"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01"}
        ).valueDateTime
    )
    assert inst.id == "krcore-observation-labresult-example-01"
    assert inst.meta.profile[0] == (
        "https://example.org/fhir/krcore/StructureDefinition/krcore-"
        "observation-labresult"
    )
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.referenceRange[0].high.code == "mg/dL"
    assert (
        inst.referenceRange[0].high.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.referenceRange[0].high.unit == "mg/dL"
    assert float(inst.referenceRange[0].high.value) == float(109.0)
    assert inst.referenceRange[0].low.code == "mg/dL"
    assert (
        inst.referenceRange[0].low.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.referenceRange[0].low.unit == "mg/dL"
    assert float(inst.referenceRange[0].low.value) == float(40.0)
    assert inst.status == "final"
    assert inst.subject.reference == "Patient/ch-example"
    assert inst.text.status == "generated"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert inst.valueQuantity.unit == "mg/dL"
    assert float(inst.valueQuantity.value) == float(76.0)


def test_observation_1(base_settings):
    """No. 1 tests collection for Observation.
    Test File: krcore-observation-labresult-example-01.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "krcore-observation-labresult-example-01.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_1(inst2)


def impl_observation_2(inst):
    assert inst.code.text == "Decimal Testing Observation"
    assert inst.component[0].code.text == "Component"
    assert inst.component[0].valueQuantity.unit == "g"
    assert float(inst.component[0].valueQuantity.value) == float(1.0)
    assert inst.component[1].code.text == "Component"
    assert inst.component[1].valueQuantity.unit == "g"
    assert float(inst.component[1].valueQuantity.value) == float(1.0)
    assert inst.component[2].code.text == "Component"
    assert inst.component[2].valueQuantity.unit == "g"
    assert float(inst.component[2].valueQuantity.value) == float(1.0)
    assert inst.component[3].code.text == "Component"
    assert inst.component[3].valueQuantity.unit == "g"
    assert float(inst.component[3].valueQuantity.value) == float(1e-17)
    assert inst.component[4].code.text == "Component"
    assert inst.component[4].valueQuantity.unit == "g"
    assert float(inst.component[4].valueQuantity.value) == float(10000000000000000)
    assert inst.component[5].code.text == "Component"
    assert inst.component[5].valueQuantity.unit == "g"
    assert float(inst.component[5].valueQuantity.value) == float(1e-24)
    assert inst.component[6].code.text == "Component"
    assert inst.component[6].valueQuantity.unit == "g"
    assert float(inst.component[6].valueQuantity.value) == float(-1e245)
    assert inst.id == "decimal"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "final"
    assert inst.text.status == "generated"


def test_observation_2(base_settings):
    """No. 2 tests collection for Observation.
    Test File: observation-decimal.json
    """
    filename = base_settings["unittest_data_dir"] / "observation-decimal.json"
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_2(inst2)


def impl_observation_3(inst):
    assert inst.category[0].coding[0].code == "survey"
    assert inst.category[0].coding[0].display == "Survey"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Survey"
    assert inst.code.coding[0].code == "9271-8"
    assert inst.code.coding[0].display == "10 minute Apgar Score"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.coding[1].code == "169922007"
    assert inst.code.coding[1].display == "Apgar at 10 minutes"
    assert (
        inst.code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "10 minute Apgar Score"
    assert inst.component[0].code.coding[0].code == "32401-2"
    assert inst.component[0].code.coding[0].display == "10 minute Apgar Color"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].code.coding[1].code == "249227004"
    assert inst.component[0].code.coding[1].display == "Apgar color score"
    assert (
        inst.component[0].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].code.text == "Apgar color score"
    assert inst.component[0].valueCodeableConcept.coding[0].code == "LA6724-4"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display
        == "Good color all over"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[0].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[0].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarcolor"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.text == "2. Good color all over"
    assert inst.component[1].code.coding[0].code == "32402-0"
    assert inst.component[1].code.coding[0].display == "10 minute Apgar Heart Rate"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].code.coding[1].code == "249223000"
    assert inst.component[1].code.coding[1].display == "Apgar heart rate score"
    assert (
        inst.component[1].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].code.text == "Apgar respiratory effort score"
    assert inst.component[1].valueCodeableConcept.coding[0].code == "LA6718-6"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].display
        == "At least 100 beats per minute"
    )
    assert (
        inst.component[1].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[1].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarheartrate"}
        ).valueUri
    )
    assert (
        inst.component[1].valueCodeableConcept.text
        == "2. At least 100 beats per minute"
    )
    assert inst.component[2].code.coding[0].code == "32404-6"
    assert (
        inst.component[2].code.coding[0].display
        == "10 minute Apgar Reflex Irritability"
    )
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].code.coding[1].code == "249226008"
    assert (
        inst.component[2].code.coding[1].display == "Apgar response to stimulus score"
    )
    assert (
        inst.component[2].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].code.text == "Apgar response to stimulus score"
    assert inst.component[2].valueCodeableConcept.coding[0].code == "LA6721-0"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "Grimace and pulling away, cough, or sneeze during suctioning"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[2].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[2].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarreflexirritability"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.text == (
        "2. Grimace and pulling away, cough, or sneeze during " "suctioning"
    )
    assert inst.component[3].code.coding[0].code == "32403-8"
    assert inst.component[3].code.coding[0].display == "10 minute Apgar Muscle Tone"
    assert (
        inst.component[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].code.coding[1].code == "249225007"
    assert inst.component[3].code.coding[1].display == "Apgar muscle tone score"
    assert (
        inst.component[3].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[3].code.text == "Apgar muscle tone score"
    assert inst.component[3].valueCodeableConcept.coding[0].code == "LA6715-2"
    assert inst.component[3].valueCodeableConcept.coding[0].display == "Active motion"
    assert (
        inst.component[3].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[3].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[3].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarmuscletone"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.text == "2. Active motion"
    assert inst.component[4].code.coding[0].code == "32405-3"
    assert (
        inst.component[4].code.coding[0].display == "10 minute Apgar Respiratory effort"
    )
    assert (
        inst.component[4].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].code.coding[1].code == "249224006"
    assert inst.component[4].code.coding[1].display == "Apgar respiratory effort score"
    assert (
        inst.component[4].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[4].code.text == "Apgar respiratory effort score"
    assert inst.component[4].valueCodeableConcept.coding[0].code == "LA6727-7"
    assert (
        inst.component[4].valueCodeableConcept.coding[0].display
        == "Good, strong cry; normal rate and effort of breathing"
    )
    assert (
        inst.component[4].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[4].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[4].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarrespiratoryeffort"}
        ).valueUri
    )
    assert (
        inst.component[4].valueCodeableConcept.text
        == "2. Good, strong cry; normal rate and effort of breathing"
    )
    assert inst.contained[0].id == "newborn"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-05-18T22:33:22Z"}
        ).valueDateTime
    )
    assert inst.id == "10minute-apgar-score"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.status == "final"
    assert inst.subject.reference == "#newborn"
    assert inst.text.status == "generated"
    assert inst.valueQuantity.code == "{score}"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.valueQuantity.value) == float(10)


def test_observation_3(base_settings):
    """No. 3 tests collection for Observation.
    Test File: observation-example-10minute-apgar-score.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-example-10minute-apgar-score.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_3(inst2)


def impl_observation_4(inst):
    assert inst.category[0].coding[0].code == "survey"
    assert inst.category[0].coding[0].display == "Survey"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Survey"
    assert inst.code.coding[0].code == "9272-6"
    assert inst.code.coding[0].display == "1 minute Apgar Score"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.coding[1].code == "169895004"
    assert inst.code.coding[1].display == "Apgar at 1 minute"
    assert (
        inst.code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "1 minute Apgar Score"
    assert inst.component[0].code.coding[0].code == "32406-1"
    assert inst.component[0].code.coding[0].display == "1 minute Apgar Color"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].code.coding[1].code == "249227004"
    assert inst.component[0].code.coding[1].display == "Apgar color score"
    assert (
        inst.component[0].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].code.text == "Apgar color score"
    assert inst.component[0].valueCodeableConcept.coding[0].code == "LA6722-8"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display
        == "The baby's whole body is completely bluish-gray or pale"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[0].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(0)
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[1].code == "0"
    assert (
        inst.component[0].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarcolor"}
        ).valueUri
    )
    assert (
        inst.component[0].valueCodeableConcept.text
        == "0. The baby's whole body is completely bluish-gray or pale"
    )
    assert inst.component[1].code.coding[0].code == "32407-9"
    assert inst.component[1].code.coding[0].display == "1 minute Apgar Heart Rate"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].code.coding[1].code == "249223000"
    assert inst.component[1].code.coding[1].display == "Apgar heart rate score"
    assert (
        inst.component[1].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].code.text == "Apgar respiratory effort score"
    assert inst.component[1].valueCodeableConcept.coding[0].code == "LA6716-0"
    assert inst.component[1].valueCodeableConcept.coding[0].display == "No heart rate"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[1].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(0)
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[1].code == "0"
    assert (
        inst.component[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarheartrate"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.text == "0. No heart rate"
    assert inst.component[2].code.coding[0].code == "32409-5"
    assert (
        inst.component[2].code.coding[0].display == "1 minute Apgar Reflex Irritability"
    )
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].code.coding[1].code == "249226008"
    assert (
        inst.component[2].code.coding[1].display == "Apgar response to stimulus score"
    )
    assert (
        inst.component[2].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].code.text == "Apgar response to stimulus score"
    assert inst.component[2].valueCodeableConcept.coding[0].code == "LA6719-4"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "No response to airways being suctioned"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[2].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(0)
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[1].code == "0"
    assert (
        inst.component[2].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarreflexirritability"}
        ).valueUri
    )
    assert (
        inst.component[2].valueCodeableConcept.text
        == "0. No response to airways being suctioned"
    )
    assert inst.component[3].code.coding[0].code == "32408-7"
    assert inst.component[3].code.coding[0].display == "1 minute Apgar Muscle Tone"
    assert (
        inst.component[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].code.coding[1].code == "249225007"
    assert inst.component[3].code.coding[1].display == "Apgar muscle tone score"
    assert (
        inst.component[3].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[3].code.text == "Apgar muscle tone score"
    assert inst.component[3].valueCodeableConcept.coding[0].code == "LA6713-7"
    assert (
        inst.component[3].valueCodeableConcept.coding[0].display == "Limp; no movement"
    )
    assert (
        inst.component[3].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[3].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(0)
    assert (
        inst.component[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.coding[1].code == "0"
    assert (
        inst.component[3].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarmuscletone"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.text == "0. Limp; no movement"
    assert inst.component[4].code.coding[0].code == "32410-3"
    assert (
        inst.component[4].code.coding[0].display == "1 minute Apgar Respiratory effort"
    )
    assert (
        inst.component[4].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].code.coding[1].code == "249224006"
    assert inst.component[4].code.coding[1].display == "Apgar respiratory effort score"
    assert (
        inst.component[4].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[4].code.text == "Apgar respiratory effort score"
    assert inst.component[4].valueCodeableConcept.coding[0].code == "LA6725-1"
    assert inst.component[4].valueCodeableConcept.coding[0].display == "Not breathing"
    assert (
        inst.component[4].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[4].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(0)
    assert (
        inst.component[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.coding[1].code == "0"
    assert (
        inst.component[4].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarrespiratoryeffort"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.text == "0. Not breathing"
    assert inst.contained[0].id == "newborn"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-05-18T22:33:22Z"}
        ).valueDateTime
    )
    assert inst.id == "1minute-apgar-score"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.status == "final"
    assert inst.subject.reference == "#newborn"
    assert inst.text.status == "generated"
    assert inst.valueQuantity.code == "{score}"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.valueQuantity.value) == float(0)


def test_observation_4(base_settings):
    """No. 4 tests collection for Observation.
    Test File: observation-example-1minute-apgar-score.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-example-1minute-apgar-score.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_4(inst2)


def impl_observation_5(inst):
    assert inst.category[0].coding[0].code == "survey"
    assert inst.category[0].coding[0].display == "Survey"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Survey"
    assert inst.code.coding[0].code == "443849008"
    assert inst.code.coding[0].display == "Apgar score at 20 minutes"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "20 minute Apgar Score"
    assert inst.component[0].code.coding[0].code == "249227004"
    assert inst.component[0].code.coding[0].display == "Apgar color score"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].code.text == "Apgar color score"
    assert inst.component[0].valueCodeableConcept.coding[0].code == "LA6724-4"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display
        == "Good color all over"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[0].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[0].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarcolor"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.text == "2. Good color all over"
    assert inst.component[1].code.coding[0].code == "249223000"
    assert inst.component[1].code.coding[0].display == "Apgar heart rate score"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].code.text == "Apgar respiratory effort score"
    assert inst.component[1].valueCodeableConcept.coding[0].code == "LA6718-6"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].display
        == "At least 100 beats per minute"
    )
    assert (
        inst.component[1].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[1].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarheartrate"}
        ).valueUri
    )
    assert (
        inst.component[1].valueCodeableConcept.text
        == "2. At least 100 beats per minute"
    )
    assert inst.component[2].code.coding[0].code == "249226008"
    assert (
        inst.component[2].code.coding[0].display == "Apgar response to stimulus score"
    )
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].code.text == "Apgar response to stimulus score"
    assert inst.component[2].valueCodeableConcept.coding[0].code == "LA6721-0"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "Grimace and pulling away, cough, or sneeze during suctioning"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[2].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[2].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarreflexirritability"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.text == (
        "2. Grimace and pulling away, cough, or sneeze during " "suctioning"
    )
    assert inst.component[3].code.coding[0].code == "249225007"
    assert inst.component[3].code.coding[0].display == "Apgar muscle tone score"
    assert (
        inst.component[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[3].code.text == "Apgar muscle tone score"
    assert inst.component[3].valueCodeableConcept.coding[0].code == "LA6715-2"
    assert inst.component[3].valueCodeableConcept.coding[0].display == "Active motion"
    assert (
        inst.component[3].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[3].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[3].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarmuscletone"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.text == "2. Active motion"
    assert inst.component[4].code.coding[0].code == "249224006"
    assert inst.component[4].code.coding[0].display == "Apgar respiratory effort score"
    assert (
        inst.component[4].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[4].code.text == "Apgar respiratory effort score"
    assert inst.component[4].valueCodeableConcept.coding[0].code == "LA6727-7"
    assert (
        inst.component[4].valueCodeableConcept.coding[0].display
        == "Good, strong cry; normal rate and effort of breathing"
    )
    assert (
        inst.component[4].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[4].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[4].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarrespiratoryeffort"}
        ).valueUri
    )
    assert (
        inst.component[4].valueCodeableConcept.text
        == "2. Good, strong cry; normal rate and effort of breathing"
    )
    assert inst.contained[0].id == "newborn"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-05-18T22:33:22Z"}
        ).valueDateTime
    )
    assert inst.id == "20minute-apgar-score"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.status == "final"
    assert inst.subject.reference == "#newborn"
    assert inst.text.status == "generated"
    assert inst.valueQuantity.code == "{score}"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.valueQuantity.value) == float(10)


def test_observation_5(base_settings):
    """No. 5 tests collection for Observation.
    Test File: observation-example-20minute-apgar-score.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-example-20minute-apgar-score.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_5(inst2)


def impl_observation_6(inst):
    assert inst.category[0].coding[0].code == "survey"
    assert inst.category[0].coding[0].display == "Survey"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Survey"
    assert inst.code.coding[0].code == "9273-4"
    assert inst.code.coding[0].display == "2 minute Apgar Score"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.text == "2 minute Apgar Score"
    assert inst.component[0].code.coding[0].code == "249227004"
    assert inst.component[0].code.coding[0].display == "Apgar color score"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].code.text == "Apgar color score"
    assert inst.component[0].valueCodeableConcept.coding[0].code == "LA6723-6"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display
        == "Good color in body with bluish hands or feet"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[0].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(1)
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[1].code == "1"
    assert (
        inst.component[0].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarcolor"}
        ).valueUri
    )
    assert (
        inst.component[0].valueCodeableConcept.text
        == "1. Good color in body with bluish hands or feet"
    )
    assert inst.component[1].code.coding[0].code == "249223000"
    assert inst.component[1].code.coding[0].display == "Apgar heart rate score"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].code.text == "Apgar respiratory effort score"
    assert inst.component[1].valueCodeableConcept.coding[0].code == "LA6720-2"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].display
        == "Fewer than 100 beats per minute"
    )
    assert (
        inst.component[1].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[1].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(1)
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[1].code == "1"
    assert (
        inst.component[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarheartrate"}
        ).valueUri
    )
    assert (
        inst.component[1].valueCodeableConcept.text
        == "1. Fewer than 100 beats per minute"
    )
    assert inst.component[2].code.coding[0].code == "249226008"
    assert (
        inst.component[2].code.coding[0].display == "Apgar response to stimulus score"
    )
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].code.text == "Apgar response to stimulus score"
    assert inst.component[2].valueCodeableConcept.coding[0].code == "LA6721-0"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "Grimace during suctioning"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[2].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(1)
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[1].code == "1"
    assert (
        inst.component[2].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarreflexirritability"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.text == "1. Grimace during suctioning"
    assert inst.component[3].code.coding[0].code == "249225007"
    assert inst.component[3].code.coding[0].display == "Apgar muscle tone score"
    assert (
        inst.component[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[3].code.text == "Apgar muscle tone score"
    assert inst.component[3].valueCodeableConcept.coding[0].code == "LA6714-5"
    assert (
        inst.component[3].valueCodeableConcept.coding[0].display
        == "Some flexion of arms and legs"
    )
    assert (
        inst.component[3].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[3].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(1)
    assert (
        inst.component[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.coding[1].code == "1"
    assert (
        inst.component[3].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarmuscletone"}
        ).valueUri
    )
    assert (
        inst.component[3].valueCodeableConcept.text
        == "1. Some flexion of arms and legs"
    )
    assert inst.component[4].code.coding[0].code == "249224006"
    assert inst.component[4].code.coding[0].display == "Apgar respiratory effort score"
    assert (
        inst.component[4].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[4].code.text == "Apgar respiratory effort score"
    assert inst.component[4].valueCodeableConcept.coding[0].code == "LA6726-9"
    assert inst.component[4].valueCodeableConcept.coding[0].display == (
        "Weak cry; may sound like whimpering, slow or irregular " "breathing"
    )
    assert (
        inst.component[4].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[4].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(1)
    assert (
        inst.component[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.coding[1].code == "1"
    assert (
        inst.component[4].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarrespiratoryeffort"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.text == (
        "1. Weak cry; may sound like whimpering, slow or irregular " "breathing"
    )
    assert inst.contained[0].id == "newborn"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-05-18T22:33:22Z"}
        ).valueDateTime
    )
    assert inst.id == "2minute-apgar-score"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.status == "final"
    assert inst.subject.reference == "#newborn"
    assert inst.text.status == "generated"
    assert inst.valueQuantity.code == "{score}"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.valueQuantity.value) == float(5)


def test_observation_6(base_settings):
    """No. 6 tests collection for Observation.
    Test File: observation-example-2minute-apgar-score.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-example-2minute-apgar-score.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_6(inst2)


def impl_observation_7(inst):
    assert inst.category[0].coding[0].code == "survey"
    assert inst.category[0].coding[0].display == "Survey"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Survey"
    assert inst.code.coding[0].code == "9274-2"
    assert inst.code.coding[0].display == "5 minute Apgar Score"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.coding[1].code == "169909004"
    assert inst.code.coding[1].display == "Apgar at 5 minutes"
    assert (
        inst.code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "5 minute Apgar Score"
    assert inst.component[0].code.coding[0].code == "32411-1"
    assert inst.component[0].code.coding[0].display == "5 minute Apgar Color"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].code.coding[1].code == "249227004"
    assert inst.component[0].code.coding[1].display == "Apgar color score"
    assert (
        inst.component[0].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].code.text == "Apgar color score"
    assert inst.component[0].valueCodeableConcept.coding[0].code == "LA6724-4"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display
        == "Good color all over"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[0].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[0].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarcolor"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.text == "2. Good color all over"
    assert inst.component[1].code.coding[0].code == "32412-9"
    assert inst.component[1].code.coding[0].display == "5 minute Apgar Heart Rate"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].code.coding[1].code == "249223000"
    assert inst.component[1].code.coding[1].display == "Apgar heart rate score"
    assert (
        inst.component[1].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].code.text == "Apgar respiratory effort score"
    assert inst.component[1].valueCodeableConcept.coding[0].code == "LA6718-6"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].display
        == "At least 100 beats per minute"
    )
    assert (
        inst.component[1].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[1].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarheartrate"}
        ).valueUri
    )
    assert (
        inst.component[1].valueCodeableConcept.text
        == "2. At least 100 beats per minute"
    )
    assert inst.component[2].code.coding[0].code == "32414-5"
    assert (
        inst.component[2].code.coding[0].display == "5 minute Apgar Reflex Irritability"
    )
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].code.coding[1].code == "249226008"
    assert (
        inst.component[2].code.coding[1].display == "Apgar response to stimulus score"
    )
    assert (
        inst.component[2].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].code.text == "Apgar response to stimulus score"
    assert inst.component[2].valueCodeableConcept.coding[0].code == "LA6721-0"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "Grimace and pulling away, cough, or sneeze during suctioning"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[2].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[2].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarreflexirritability"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.text == (
        "2. Grimace and pulling away, cough, or sneeze during " "suctioning"
    )
    assert inst.component[3].code.coding[0].code == "32413-7"
    assert inst.component[3].code.coding[0].display == "5 minute Apgar Muscle Tone"
    assert (
        inst.component[3].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].code.coding[1].code == "249225007"
    assert inst.component[3].code.coding[1].display == "Apgar muscle tone score"
    assert (
        inst.component[3].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[3].code.text == "Apgar muscle tone score"
    assert inst.component[3].valueCodeableConcept.coding[0].code == "LA6715-2"
    assert inst.component[3].valueCodeableConcept.coding[0].display == "Active motion"
    assert (
        inst.component[3].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[3].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[3].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[3].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarmuscletone"}
        ).valueUri
    )
    assert inst.component[3].valueCodeableConcept.text == "2. Active motion"
    assert inst.component[4].code.coding[0].code == "32415-2"
    assert (
        inst.component[4].code.coding[0].display == "5 minute Apgar Respiratory effort"
    )
    assert (
        inst.component[4].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].code.coding[1].code == "249224006"
    assert inst.component[4].code.coding[1].display == "Apgar respiratory effort score"
    assert (
        inst.component[4].code.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[4].code.text == "Apgar respiratory effort score"
    assert inst.component[4].valueCodeableConcept.coding[0].code == "LA6727-7"
    assert (
        inst.component[4].valueCodeableConcept.coding[0].display
        == "Good, strong cry; normal rate and effort of breathing"
    )
    assert (
        inst.component[4].valueCodeableConcept.coding[0].extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/itemWeight"}
        ).valueUri
    )
    assert float(
        inst.component[4].valueCodeableConcept.coding[0].extension[0].valueDecimal
    ) == float(2)
    assert (
        inst.component[4].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.component[4].valueCodeableConcept.coding[1].code == "2"
    assert (
        inst.component[4].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.ped/apgarrespiratoryeffort"}
        ).valueUri
    )
    assert (
        inst.component[4].valueCodeableConcept.text
        == "2. Good, strong cry; normal rate and effort of breathing"
    )
    assert inst.contained[0].id == "newborn"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-05-18T22:33:22Z"}
        ).valueDateTime
    )
    assert inst.id == "5minute-apgar-score"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.status == "final"
    assert inst.subject.reference == "#newborn"
    assert inst.text.status == "generated"
    assert inst.valueQuantity.code == "{score}"
    assert (
        inst.valueQuantity.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.valueQuantity.value) == float(10)


def test_observation_7(base_settings):
    """No. 7 tests collection for Observation.
    Test File: observation-example-5minute-apgar-score.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "observation-example-5minute-apgar-score.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_7(inst2)


def impl_observation_8(inst):
    assert inst.category[0].coding[0].code == "exam"
    assert inst.category[0].coding[0].display == "Exam"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "43478001"
    assert inst.code.coding[0].display == "Abdominal tenderness (finding)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Abdominal tenderness"
    assert (
        inst.effectivePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2018-04-02T10:30:10+01:00"}
        ).valueDateTime
    )
    assert inst.encounter.reference == "Encounter/example"
    assert inst.id == "abdo-tender"
    assert inst.interpretation[0].coding[0].code == "A"
    assert inst.interpretation[0].coding[0].display == "Abnormal"
    assert (
        inst.interpretation[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation"
            }
        ).valueUri
    )
    assert inst.interpretation[0].text == "Abnormal"
    assert (
        inst.issued
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-04-03T15:30:10+01:00"}
        ).valueInstant
    )
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "final"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"
    assert inst.valueBoolean is True


def test_observation_8(base_settings):
    """No. 8 tests collection for Observation.
    Test File: observation-example-abdo-tender.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "observation-example-abdo-tender.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_8(inst2)


def impl_observation_9(inst):
    assert inst.category[0].coding[0].code == "social-history"
    assert inst.category[0].coding[0].display == "Social History"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Social History"
    assert inst.code.coding[0].code == "alcohol-type"
    assert inst.code.coding[0].display == "Type of alcohol consumed"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme-rehab.org"}
        ).valueUri
    )
    assert inst.code.text == "Type of alcohol consumed"
    assert inst.component[0].code.coding[0].code == "alcohol-type"
    assert (
        inst.component[0].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme-rehab.org"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.coding[0].code == "35748005"
    assert (
        inst.component[0].valueCodeableConcept.coding[0].display == "Wine (substance)"
    )
    assert (
        inst.component[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[0].valueCodeableConcept.text == "Wine"
    assert inst.component[1].code.coding[0].code == "alcohol-type"
    assert (
        inst.component[1].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme-rehab.org"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.coding[0].code == "53410008"
    assert (
        inst.component[1].valueCodeableConcept.coding[0].display == "Beer (substance)"
    )
    assert (
        inst.component[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[1].valueCodeableConcept.text == "Beer"
    assert inst.component[2].code.coding[0].code == "alcohol-type"
    assert (
        inst.component[2].code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme-rehab.org"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.coding[0].code == "6524003"
    assert (
        inst.component[2].valueCodeableConcept.coding[0].display
        == "Distilled spirits (substance)"
    )
    assert (
        inst.component[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.component[2].valueCodeableConcept.text == "Liquor"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-12-11T04:44:16Z"}
        ).valueDateTime
    )
    assert inst.id == "alcohol-type"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "final"
    assert inst.subject.display == "Peter James Chalmers"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_observation_9(base_settings):
    """No. 9 tests collection for Observation.
    Test File: observation-example-alcohol-type.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "observation-example-alcohol-type.json"
    )
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_9(inst2)


def impl_observation_10(inst):
    assert inst.category[0].coding[0].code == "laboratory"
    assert inst.category[0].coding[0].display == "Laboratory"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/observation-category"}
        ).valueUri
    )
    assert inst.category[0].text == "Laboratory"
    assert inst.code.coding[0].code == "34532-2"
    assert (
        inst.code.coding[0].display
        == " Blood type and Indirect antibody screen panel - Blood"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.text == "Blood Group Panel"
    assert (
        inst.effectiveDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2018-03-11T16:07:54+00:00"}
        ).valueDateTime
    )
    assert inst.hasMember[0].reference == "Observation/bloodgroup"
    assert inst.hasMember[1].reference == "Observation/rhstatus"
    assert inst.id == "bgpanel"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "final"
    assert inst.subject.reference == "Patient/infant"
    assert inst.text.status == "generated"


def test_observation_10(base_settings):
    """No. 10 tests collection for Observation.
    Test File: observation-example-bgpanel.json
    """
    filename = base_settings["unittest_data_dir"] / "observation-example-bgpanel.json"
    inst = observation.Observation.model_validate_json(filename.read_bytes())
    assert "Observation" == inst.get_resource_type()

    impl_observation_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Observation" == data["resourceType"]

    inst2 = observation.Observation(**data)
    impl_observation_10(inst2)
