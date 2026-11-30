# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Medication
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import medication
from .conftest import ExternalValidatorModel


def impl_medication_1(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-22"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "9494788"
    assert inst.code.coding[0].code == "0409-6531-02"
    assert (
        inst.code.coding[0].display
        == "Vancomycin Hydrochloride (VANCOMYCIN HYDROCHLORIDE)"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385219001"
    assert inst.doseForm.coding[0].display == "Injection Solution (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0301"
    assert inst.identifier[0].id == "123456789"
    assert inst.ingredient[0].isActive is True
    assert inst.ingredient[0].item.concept.coding[0].code == "66955"
    assert (
        inst.ingredient[0].item.concept.coding[0].display == "Vancomycin Hydrochloride"
    )
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(10)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(500)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.text.status == "generated"


def test_medication_1(base_settings):
    """No. 1 tests collection for Medication.
    Test File: medicationexample0301.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0301.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_1(inst2)


def impl_medication_2(inst):
    assert inst.code.coding[0].code == "0206-8862-02"
    assert (
        inst.code.coding[0].display == "Zosyn (piperacillin/tazobactam) 4.5gm injection"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385219001"
    assert inst.doseForm.coding[0].display == "Injection solution (qualifier vallue)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0302"
    assert inst.ingredient[0].item.concept.coding[0].code == "203134"
    assert inst.ingredient[0].item.concept.coding[0].display == "Piperacillin Sodium"
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(20)
    assert inst.ingredient[0].strengthRatio.numerator.code == "g"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(4)
    assert inst.ingredient[1].item.concept.coding[0].code == "221167"
    assert inst.ingredient[1].item.concept.coding[0].display == "Tazobactam Sodium"
    assert (
        inst.ingredient[1].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[1].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[1].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.denominator.value) == float(20)
    assert inst.ingredient[1].strengthRatio.numerator.code == "g"
    assert (
        inst.ingredient[1].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.numerator.value) == float(0.5)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_2(base_settings):
    """No. 2 tests collection for Medication.
    Test File: medicationexample0302.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0302.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_2(inst2)


def impl_medication_3(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-22"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "9494788"
    assert inst.code.coding[0].code == "1594660"
    assert inst.code.coding[0].display == "Alemtuzumab 10mg/ml (Lemtrada)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385219001"
    assert inst.doseForm.coding[0].display == "Injection solution (qualifier vallue)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0303"
    assert inst.ingredient[0].item.concept.coding[0].code == "129472003"
    assert (
        inst.ingredient[0].item.concept.coding[0].display == "Alemtuzamab (substance)"
    )
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1.2)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(12)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_3(base_settings):
    """No. 3 tests collection for Medication.
    Test File: medicationexample0303.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0303.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_3(inst2)


def impl_medication_4(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-22"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "9494788"
    assert inst.code.coding[0].code == "76388-713-25"
    assert inst.code.coding[0].display == "Myleran 2mg tablet, film coated"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385057009"
    assert inst.doseForm.coding[0].display == "Film-coated tablet (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0304"
    assert inst.ingredient[0].item.concept.coding[0].code == "387138002"
    assert inst.ingredient[0].item.concept.coding[0].display == "Busulfan (substance)"
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(2)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_4(base_settings):
    """No. 4 tests collection for Medication.
    Test File: medicationexample0304.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0304.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_4(inst2)


def impl_medication_5(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-22"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "9494788"
    assert inst.code.coding[0].code == "24208-813-10"
    assert inst.code.coding[0].display == "Timoptic 5mg/ml solution"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "75359005"
    assert inst.doseForm.coding[0].display == "Opthalmic Solution (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0305"
    assert inst.ingredient[0].item.concept.coding[0].code == "75359005"
    assert (
        inst.ingredient[0].item.concept.coding[0].display
        == "Timolol Maleate (substance)"
    )
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(5)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_5(base_settings):
    """No. 5 tests collection for Medication.
    Test File: medicationexample0305.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0305.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_5(inst2)


def impl_medication_6(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-31"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "12345"
    assert inst.code.coding[0].code == "51144-050-01"
    assert inst.code.coding[0].display == "Adcetris"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "421637006"
    assert inst.doseForm.coding[0].display == (
        "Lyophilized powder for injectable solution (qualifier value)" " "
    )
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0306"
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_6(base_settings):
    """No. 6 tests collection for Medication.
    Test File: medicationexample0306.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0306.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_6(inst2)


def impl_medication_7(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-10-31"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "12345"
    assert inst.code.coding[0].code == "0169-7501-11"
    assert inst.code.coding[0].display == "Novolog 100u/ml"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385219001"
    assert inst.doseForm.coding[0].display == "Injection solution (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0307"
    assert inst.ingredient[0].item.concept.coding[0].code == "325072002"
    assert (
        inst.ingredient[0].item.concept.coding[0].display
        == "Insulin Aspart (substance)"
    )
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "mL"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "U"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(100)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_7(base_settings):
    """No. 7 tests collection for Medication.
    Test File: medicationexample0307.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0307.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_7(inst2)


def impl_medication_8(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-07-31"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "658484"
    assert inst.code.coding[0].code == "63481-623-70"
    assert inst.code.coding[0].display == "Percocet tablet"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385055001"
    assert inst.doseForm.coding[0].display == "Tablet dose form (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0308"
    assert inst.ingredient[0].item.concept.coding[0].code == "82063"
    assert inst.ingredient[0].item.concept.coding[0].display == "Oxycodone HCl"
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(5)
    assert inst.ingredient[1].item.concept.coding[0].code == "161"
    assert inst.ingredient[1].item.concept.coding[0].display == "Acetaminophen"
    assert (
        inst.ingredient[1].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[1].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[1].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[1].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[1].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.numerator.value) == float(325)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_8(base_settings):
    """No. 8 tests collection for Medication.
    Test File: medicationexample0308.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0308.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_8(inst2)


def impl_medication_9(inst):
    assert (
        inst.batch.expirationDate
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-05-22"}
        ).valueDateTime
    )
    assert inst.batch.lotNumber == "9494788"
    assert inst.code.coding[0].code == "50580-608-02"
    assert inst.code.coding[0].display == "Tylenol PM"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/ndc"}
        ).valueUri
    )
    assert inst.contained[0].id == "mmanu"
    assert inst.doseForm.coding[0].code == "385057009"
    assert inst.doseForm.coding[0].display == "Film-coated tablet (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0309"
    assert inst.ingredient[0].item.concept.coding[0].code == "315266"
    assert inst.ingredient[0].item.concept.coding[0].display == "Acetaminophen 500 MG"
    assert (
        inst.ingredient[0].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[0].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(500)
    assert inst.ingredient[1].item.concept.coding[0].code == "901813"
    assert (
        inst.ingredient[1].item.concept.coding[0].display
        == "Diphenhydramine Hydrochloride 25 mg"
    )
    assert (
        inst.ingredient[1].item.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.nlm.nih.gov/research/umls/rxnorm"}
        ).valueUri
    )
    assert inst.ingredient[1].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[1].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[1].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[1].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[1].strengthRatio.numerator.value) == float(25)
    assert inst.marketingAuthorizationHolder.reference == "#mmanu"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_9(base_settings):
    """No. 9 tests collection for Medication.
    Test File: medicationexample0309.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0309.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_9(inst2)


def impl_medication_10(inst):
    assert inst.code.coding[0].code == "430127000"
    assert inst.code.coding[0].display == "Oral Form Oxycodone (product)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.contained[0].id == "sub03"
    assert inst.doseForm.coding[0].code == "385055001"
    assert inst.doseForm.coding[0].display == "Tablet dose form (qualifier value)"
    assert (
        inst.doseForm.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.id == "med0310"
    assert inst.ingredient[0].item.reference.reference == "#sub03"
    assert inst.ingredient[0].strengthRatio.denominator.code == "TAB"
    assert (
        inst.ingredient[0].strengthRatio.denominator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-orderableDrugForm"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.denominator.value) == float(1)
    assert inst.ingredient[0].strengthRatio.numerator.code == "mg"
    assert (
        inst.ingredient[0].strengthRatio.numerator.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unitsofmeasure.org"}
        ).valueUri
    )
    assert float(inst.ingredient[0].strengthRatio.numerator.value) == float(5)
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.text.status == "generated"


def test_medication_10(base_settings):
    """No. 10 tests collection for Medication.
    Test File: medicationexample0310.json
    """
    filename = base_settings["unittest_data_dir"] / "medicationexample0310.json"
    inst = medication.Medication.model_validate_json(filename.read_bytes())
    assert "Medication" == inst.get_resource_type()

    impl_medication_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Medication" == data["resourceType"]

    inst2 = medication.Medication(**data)
    impl_medication_10(inst2)
