# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Patient
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import patient
from .conftest import ExternalValidatorModel


def impl_patient_1(inst):
    assert inst.address[0].city == "PleasantVille"
    assert inst.address[0].line[0] == "534 Erewhon St"
    assert inst.address[0].postalCode == "3999"
    assert inst.address[0].state == "Vic"
    assert inst.address[0].use == "home"
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1974-12"}).valueDate
    )
    assert inst.contact[0].name.family == "du Marché"
    assert inst.contact[0].name.given[0] == "Bénédicte"
    assert inst.contact[0].name.given[1] == "Denise"
    assert inst.contact[0].name.given[2] == "Marie"
    assert inst.contact[0].relationship[0].coding[0].code == "partner"
    assert (
        inst.contact[0].relationship[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/fhir/CodeSystem/patient-contact-relationship"
            }
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "phone"
    assert inst.contact[0].telecom[0].value == "+33 (237) 998327"
    assert inst.contained[0].id == "pic1"
    assert inst.contained[1].id == "org3141"
    assert inst.deceasedBoolean is True
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/StructureDefinition/patientAvatar"}
        ).valueUri
    )
    assert inst.extension[0].valueReference.display == "Duck image"
    assert inst.extension[0].valueReference.reference == "#pic1"
    assert (
        inst.extension[1].extension[0].url
        == ExternalValidatorModel.model_validate({"valueUri": "nestedA"}).valueUri
    )
    assert inst.extension[1].extension[0].valueCoding.code == "AB45"
    assert (
        inst.extension[1].extension[0].valueCoding.extension[0].extension[0].url
        == ExternalValidatorModel.model_validate({"valueUri": "extra1"}).valueUri
    )
    assert (
        inst.extension[1].extension[0].valueCoding.extension[0].extension[0].valueString
        == "extra info"
    )
    assert (
        inst.extension[1].extension[0].valueCoding.extension[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/fhir/StructureDefinition/extraforcodingWithExt"
            }
        ).valueUri
    )
    assert (
        inst.extension[1].extension[0].valueCoding.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/fhir/StructureDefinition/extraforcodingWithValue"
            }
        ).valueUri
    )
    assert inst.extension[1].extension[0].valueCoding.extension[1].valueInteger == 45
    assert (
        inst.extension[1].extension[0].valueCoding.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://demo.org/id/4"}
        ).valueUri
    )
    assert (
        inst.extension[1].extension[1].extension[0].url
        == ExternalValidatorModel.model_validate({"valueUri": "nestedB1"}).valueUri
    )
    assert inst.extension[1].extension[1].extension[0].valueString == "hello"
    assert inst.extension[1].extension[1].id == "q4"
    assert (
        inst.extension[1].extension[1].url
        == ExternalValidatorModel.model_validate({"valueUri": "nestedB"}).valueUri
    )
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/fhir/StructureDefinition/complexExtensionExample"
            }
        ).valueUri
    )
    assert inst.gender == "male"
    assert inst.generalPractitioner[0].reference == "#org3141"
    assert (
        inst.identifier[0].period.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2001-05-06"}
        ).valueDateTime
    )
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:1.2.36.146.595.217.0.1"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "12345"
    assert inst.managingOrganization.reference == "Organization/1"
    assert (
        inst.maritalStatus.extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/StructureDefinition/nullFlavor"}
        ).valueUri
    )
    assert inst.maritalStatus.extension[0].valueCode == "ASKU"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.modifierExtension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/StructureDefinition/pi"}
        ).valueUri
    )
    assert float(inst.modifierExtension[0].valueDecimal) == float(3.141592653589793)
    assert (
        inst.modifierExtension[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/fhir/StructureDefinition/max-decimal-precision"
            }
        ).valueUri
    )
    assert float(inst.modifierExtension[1].valueDecimal) == float(1.0006502214162465)
    assert inst.multipleBirthInteger == 3
    assert inst.name[0].family == "Chalmers"
    assert inst.name[0].given[0] == "Peter"
    assert inst.name[0].given[1] == "James"
    assert inst.name[0].use == "official"
    assert inst.name[1].given[0] == "Jim"
    assert inst.name[1].use == "usual"
    assert inst.telecom[0].use == "home"
    assert inst.telecom[1].system == "phone"
    assert inst.telecom[1].use == "work"
    assert inst.telecom[1].value == "(03) 5555 6473"
    assert inst.text.status == "generated"


def test_patient_1(base_settings):
    """No. 1 tests collection for Patient.
    Test File: json-edge-cases.json
    """
    filename = base_settings["unittest_data_dir"] / "json-edge-cases.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_1(inst2)


def impl_patient_2(inst):
    assert inst.active is True
    assert inst.contact[0].organization.display == "Walt Disney Corporation"
    assert inst.contact[0].organization.reference == "Organization/1"
    assert inst.contact[0].relationship[0].coding[0].code == "E"
    assert (
        inst.contact[0].relationship[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0131"}
        ).valueUri
    )
    assert inst.gender == "male"
    assert inst.id == "pat1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:0.1.2.3.4.5.6.7"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "MR"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "654321"
    assert inst.link[0].other.reference == "Patient/pat2"
    assert inst.link[0].type == "seealso"
    assert inst.managingOrganization.display == "ACME Healthcare, Inc"
    assert inst.managingOrganization.reference == "Organization/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].family == "Donald"
    assert inst.name[0].given[0] == "Duck"
    assert inst.name[0].use == "official"
    assert inst.photo[0].contentType == "image/gif"
    assert inst.text.status == "generated"


def test_patient_2(base_settings):
    """No. 2 tests collection for Patient.
    Test File: patient-example-a.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-a.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_2(inst2)


def impl_patient_3(inst):
    assert inst.active is True
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "2010-03-23"}).valueDate
    )
    assert inst.contact[0].name.family == "Chalmers"
    assert inst.contact[0].name.given[0] == "Peter"
    assert inst.contact[0].name.given[1] == "James"
    assert inst.contact[0].relationship[0].coding[0].code == "C"
    assert (
        inst.contact[0].relationship[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0131"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "phone"
    assert inst.contact[0].telecom[0].use == "work"
    assert inst.contact[0].telecom[0].value == "(03) 5555 6473"
    assert (
        inst.extension[0].extension[0].url
        == ExternalValidatorModel.model_validate({"valueUri": "species"}).valueUri
    )
    assert (
        inst.extension[0].extension[0].valueCodeableConcept.coding[0].code == "canislf"
    )
    assert (
        inst.extension[0].extension[0].valueCodeableConcept.coding[0].display == "Dog"
    )
    assert (
        inst.extension[0].extension[0].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/animal-species"}
        ).valueUri
    )
    assert (
        inst.extension[0].extension[1].url
        == ExternalValidatorModel.model_validate({"valueUri": "breed"}).valueUri
    )
    assert (
        inst.extension[0].extension[1].valueCodeableConcept.coding[0].code == "58108001"
    )
    assert (
        inst.extension[0].extension[1].valueCodeableConcept.coding[0].display
        == "Golden retriever"
    )
    assert (
        inst.extension[0].extension[1].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.extension[0].extension[1].valueCodeableConcept.coding[1].code == "gret"
    assert (
        inst.extension[0].extension[1].valueCodeableConcept.coding[1].display
        == "Golden Retriever"
    )
    assert (
        inst.extension[0].extension[1].valueCodeableConcept.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/CodeSystem/animal-breed"}
        ).valueUri
    )
    assert (
        inst.extension[0].extension[2].url
        == ExternalValidatorModel.model_validate({"valueUri": "genderStatus"}).valueUri
    )
    assert (
        inst.extension[0].extension[2].valueCodeableConcept.coding[0].code == "neutered"
    )
    assert (
        inst.extension[0].extension[2].valueCodeableConcept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/animal-genderstatus"}
        ).valueUri
    )
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/StructureDefinition/patient-animal"}
        ).valueUri
    )
    assert inst.gender == "female"
    assert inst.id == "animal"
    assert inst.identifier[0].assigner.display == "Maroondah City Council"
    assert (
        inst.identifier[0].period.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2010-05-31"}
        ).valueDateTime
    )
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.maroondah.vic.gov.au/AnimalRegFees.aspx"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Dog Tag"
    assert inst.identifier[0].value == "1234123"
    assert inst.managingOrganization.display == "Pete's Vetinary Services"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].given[0] == "Kenzi"
    assert inst.name[0].use == "usual"
    assert inst.text.status == "generated"


def test_patient_3(base_settings):
    """No. 3 tests collection for Patient.
    Test File: patient-example-animal.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-animal.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_3(inst2)


def impl_patient_4(inst):
    assert inst.active is True
    assert inst.gender == "other"
    assert inst.id == "pat2"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:0.1.2.3.4.5.6.7"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "MR"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "123456"
    assert inst.link[0].other.reference == "Patient/pat1"
    assert inst.link[0].type == "seealso"
    assert inst.managingOrganization.display == "ACME Healthcare, Inc"
    assert inst.managingOrganization.reference == "Organization/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].family == "Donald"
    assert inst.name[0].given[0] == "Duck"
    assert inst.name[0].given[1] == "D"
    assert inst.name[0].use == "official"
    assert inst.photo[0].contentType == "image/gif"
    assert inst.text.status == "generated"


def test_patient_4(base_settings):
    """No. 4 tests collection for Patient.
    Test File: patient-example-b.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-b.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_4(inst2)


def impl_patient_5(inst):
    assert inst.active is True
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1982-01-23"}).valueDate
    )
    assert (
        inst.deceasedDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-02-14T13:42:00+10:00"}
        ).valueDateTime
    )
    assert inst.gender == "male"
    assert inst.id == "pat3"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:0.1.2.3.4.5.6.7"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "MR"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "123457"
    assert inst.managingOrganization.display == "ACME Healthcare, Inc"
    assert inst.managingOrganization.reference == "Organization/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].family == "Notsowell"
    assert inst.name[0].given[0] == "Simon"
    assert inst.name[0].use == "official"
    assert inst.text.status == "generated"


def test_patient_5(base_settings):
    """No. 5 tests collection for Patient.
    Test File: patient-example-c.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-c.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_5(inst2)


def impl_patient_6(inst):
    assert inst.active is True
    assert inst.address[0].city == "上海市"
    assert inst.address[0].district == "黄埔区"
    assert inst.address[0].line[0] == "马当路190号"
    assert (
        inst.address[0].period.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "1974-12-25"}
        ).valueDateTime
    )
    assert inst.address[0].postalCode == "200000"
    assert inst.address[0].type == "both"
    assert inst.address[0].use == "home"
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1974-12-25"}).valueDate
    )
    assert inst.deceasedBoolean is False
    assert inst.gender == "male"
    assert inst.id == "ch-example"
    assert inst.identifier[0].assigner.display == "市卫生局"
    assert (
        inst.identifier[0].period.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2001-05-06"}
        ).valueDateTime
    )
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:1.2.36.146.595.217.0.1"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "MR"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "3112219680806371X"
    assert inst.managingOrganization.display == "上海东方医院"
    assert inst.managingOrganization.reference == "Organization/1"
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2016-05-16T00:55:52Z"}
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
    assert inst.meta.versionId == "1"
    assert inst.name[0].text == "张无忌"
    assert inst.name[0].use == "official"
    assert inst.telecom[0].use == "home"
    assert inst.telecom[1].system == "phone"
    assert inst.telecom[1].use == "work"
    assert inst.telecom[1].value == "18337177888"
    assert inst.text.status == "generated"


def test_patient_6(base_settings):
    """No. 6 tests collection for Patient.
    Test File: patient-example-chinese.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-chinese.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_6(inst2)


def impl_patient_7(inst):
    assert inst.active is True
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1982-08-02"}).valueDate
    )
    assert inst.deceasedBoolean is True
    assert inst.gender == "female"
    assert inst.id == "pat4"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:0.1.2.3.4.5.6.7"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "MR"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "123458"
    assert inst.managingOrganization.display == "ACME Healthcare, Inc"
    assert inst.managingOrganization.reference == "Organization/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].family == "Notsowell"
    assert inst.name[0].given[0] == "Sandy"
    assert inst.name[0].use == "official"
    assert inst.text.status == "generated"


def test_patient_7(base_settings):
    """No. 7 tests collection for Patient.
    Test File: patient-example-d.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-d.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_7(inst2)


def impl_patient_8(inst):
    assert inst.active is True
    assert (
        inst.extension[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://nema.org/fhir/extensions#0010:1010"}
        ).valueUri
    )
    assert inst.extension[0].valueQuantity.unit == "Y"
    assert float(inst.extension[0].valueQuantity.value) == float(56)
    assert (
        inst.extension[1].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://nema.org/fhir/extensions#0010:1020"}
        ).valueUri
    )
    assert inst.extension[1].valueQuantity.unit == "m"
    assert float(inst.extension[1].valueQuantity.value) == float(1.83)
    assert (
        inst.extension[2].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://nema.org/fhir/extensions#0010:1030"}
        ).valueUri
    )
    assert inst.extension[2].valueQuantity.unit == "kg"
    assert float(inst.extension[2].valueQuantity.value) == float(72.58)
    assert inst.gender == "male"
    assert inst.id == "dicom"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://nema.org/examples/patients"}
        ).valueUri
    )
    assert inst.identifier[0].value == "MINT1234"
    assert inst.managingOrganization.reference == "Organization/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.name[0].family == "MINT_TEST"
    assert inst.text.status == "generated"


def test_patient_8(base_settings):
    """No. 8 tests collection for Patient.
    Test File: patient-example-dicom.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-dicom.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_8(inst2)


def impl_patient_9(inst):
    assert inst.active is True
    assert inst.address[0].city == "Amsterdam"
    assert inst.address[0].country == "NLD"
    assert inst.address[0].line[0] == "Van Egmondkade 23"
    assert inst.address[0].postalCode == "1024 RJ"
    assert inst.address[0].use == "home"
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1944-11-17"}).valueDate
    )
    assert inst.communication[0].language.coding[0].code == "nl"
    assert inst.communication[0].language.coding[0].display == "Dutch"
    assert (
        inst.communication[0].language.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:bcp:47"}
        ).valueUri
    )
    assert inst.communication[0].language.text == "Nederlands"
    assert inst.communication[0].preferred is True
    assert inst.contact[0].name.family == "Abels"
    assert inst.contact[0].name.given[0] == "Sarah"
    assert inst.contact[0].name.use == "usual"
    assert inst.contact[0].relationship[0].coding[0].code == "C"
    assert (
        inst.contact[0].relationship[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0131"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "phone"
    assert inst.contact[0].telecom[0].use == "mobile"
    assert inst.contact[0].telecom[0].value == "0690383372"
    assert inst.deceasedBoolean is False
    assert inst.gender == "male"
    assert inst.id == "f001"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.6.3"}
        ).valueUri
    )
    assert inst.identifier[0].use == "usual"
    assert inst.identifier[0].value == "738472983"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.6.3"}
        ).valueUri
    )
    assert inst.identifier[1].use == "usual"
    assert inst.managingOrganization.display == "Burgers University Medical Centre"
    assert inst.managingOrganization.reference == "Organization/f001"
    assert inst.maritalStatus.coding[0].code == "M"
    assert inst.maritalStatus.coding[0].display == "Married"
    assert (
        inst.maritalStatus.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus"}
        ).valueUri
    )
    assert inst.maritalStatus.text == "Getrouwd"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.multipleBirthBoolean is True
    assert inst.name[0].family == "van de Heuvel"
    assert inst.name[0].given[0] == "Pieter"
    assert inst.name[0].suffix[0] == "MSc"
    assert inst.name[0].use == "usual"
    assert inst.telecom[0].system == "phone"
    assert inst.telecom[0].use == "mobile"
    assert inst.telecom[0].value == "0648352638"
    assert inst.telecom[1].system == "email"
    assert inst.telecom[1].use == "home"
    assert inst.telecom[1].value == "p.heuvel@gmail.com"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><p><b>Pieter van'
        " de Heuvel </b> male, DoB: 1944-11-17 ( id: 738472983 "
        "(USUAL))</p></div>"
    )
    assert inst.text.status == "generated"


def test_patient_9(base_settings):
    """No. 9 tests collection for Patient.
    Test File: patient-example-f001-pieter.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-f001-pieter.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_9(inst2)


def impl_patient_10(inst):
    assert inst.active is True
    assert inst.address[0].city == "Amsterdam"
    assert inst.address[0].country == "NLD"
    assert inst.address[0].line[0] == "Bos en Lommerplein 280"
    assert inst.address[0].postalCode == "1055RW"
    assert inst.address[0].use == "home"
    assert (
        inst.birthDate
        == ExternalValidatorModel.model_validate({"valueDate": "1960-03-13"}).valueDate
    )
    assert inst.communication[0].language.coding[0].code == "nl-NL"
    assert inst.communication[0].language.coding[0].display == "Dutch"
    assert (
        inst.communication[0].language.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:bcp:47"}
        ).valueUri
    )
    assert inst.communication[0].preferred is True
    assert inst.contact[0].name.text == "Ariadne Bor-Jansma"
    assert inst.contact[0].name.use == "usual"
    assert inst.contact[0].relationship[0].coding[0].code == "127850001"
    assert inst.contact[0].relationship[0].coding[0].display == "Wife"
    assert (
        inst.contact[0].relationship[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.contact[0].relationship[0].coding[1].code == "N"
    assert (
        inst.contact[0].relationship[0].coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0131"}
        ).valueUri
    )
    assert inst.contact[0].relationship[0].coding[2].code == "WIFE"
    assert (
        inst.contact[0].relationship[0].coding[2].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-RoleCode"}
        ).valueUri
    )
    assert inst.contact[0].telecom[0].system == "phone"
    assert inst.contact[0].telecom[0].use == "home"
    assert inst.contact[0].telecom[0].value == "+31201234567"
    assert inst.deceasedBoolean is False
    assert inst.gender == "male"
    assert inst.id == "f201"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.6.3"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "BSN"
    assert inst.identifier[0].use == "official"
    assert inst.identifier[0].value == "123456789"
    assert (
        inst.identifier[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.6.3"}
        ).valueUri
    )
    assert inst.identifier[1].type.text == "BSN"
    assert inst.identifier[1].use == "official"
    assert inst.identifier[1].value == "123456789"
    assert inst.managingOrganization.display == "AUMC"
    assert inst.managingOrganization.reference == "Organization/f201"
    assert inst.maritalStatus.coding[0].code == "36629006"
    assert inst.maritalStatus.coding[0].display == "Legally married"
    assert (
        inst.maritalStatus.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.maritalStatus.coding[1].code == "M"
    assert (
        inst.maritalStatus.coding[1].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus"}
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
    assert inst.multipleBirthBoolean is False
    assert inst.name[0].family == "Bor"
    assert inst.name[0].given[0] == "Roelof Olaf"
    assert inst.name[0].prefix[0] == "Drs."
    assert inst.name[0].suffix[0] == "PDEng."
    assert inst.name[0].text == "Roel"
    assert inst.name[0].use == "official"
    assert inst.photo[0].contentType == "image/jpeg"
    assert (
        inst.photo[0].url
        == ExternalValidatorModel.model_validate({"valueUrl": "Binary/f006"}).valueUrl
    )
    assert inst.telecom[0].system == "phone"
    assert inst.telecom[0].use == "mobile"
    assert inst.telecom[0].value == "+31612345678"
    assert inst.telecom[1].system == "phone"
    assert inst.telecom[1].use == "home"
    assert inst.telecom[1].value == "+31201234567"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml"><p><b>Roel(OFFIC'
        "IAL)</b> male, DoB: 1960-03-13 ( BSN: 123456789 "
        "(OFFICIAL))</p></div>"
    )
    assert inst.text.status == "generated"


def test_patient_10(base_settings):
    """No. 10 tests collection for Patient.
    Test File: patient-example-f201-roel.json
    """
    filename = base_settings["unittest_data_dir"] / "patient-example-f201-roel.json"
    inst = patient.Patient.model_validate_json(filename.read_bytes())
    assert "Patient" == inst.get_resource_type()

    impl_patient_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Patient" == data["resourceType"]

    inst2 = patient.Patient(**data)
    impl_patient_10(inst2)
