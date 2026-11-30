# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ServiceRequest
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import servicerequest
from .conftest import ExternalValidatorModel


def impl_servicerequest_1(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-03-05"}
        ).valueDateTime
    )
    assert inst.basedOn[0].display == "Maternity care plan"
    assert inst.basedOn[0].reference == "CarePlan/preg"
    assert inst.code.coding[0].code == "62013009"
    assert inst.code.coding[0].display == "Ambulating patient (procedure)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Ambulation"
    assert inst.id == "ambulation"
    assert inst.identifier[0].value == "45678"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.reasonReference[0].display == "Blood Pressure"
    assert inst.reasonReference[0].reference == "Observation/blood-pressure"
    assert inst.requester.display == "Dr. Beverly Crusher"
    assert (
        inst.requester.reference == "Practitioner/3ad0687e-f477-468c-afd5-fcc2bf897809"
    )
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_servicerequest_1(base_settings):
    """No. 1 tests collection for ServiceRequest.
    Test File: servicerequest-example-ambulation.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-ambulation.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_1(inst2)


def impl_servicerequest_2(inst):
    assert inst.code.text == "Appendectomy"
    assert inst.id == "appendectomy-narrative"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "completed"
    assert inst.subject.display == "Paula Patient"
    assert inst.text.status == "additional"


def test_servicerequest_2(base_settings):
    """No. 2 tests collection for ServiceRequest.
    Test File: servicerequest-example-appendectomy.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-appendectomy.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_2(inst2)


def impl_servicerequest_3(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-03-05"}
        ).valueDateTime
    )
    assert inst.code.coding[0].code == "76164006"
    assert inst.code.coding[0].display == "Biopsy of colon (procedure)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Biopsy of colon"
    assert inst.id == "colon-biopsy"
    assert inst.identifier[0].value == "12345"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].display == "Dr Adam Careful"
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.requester.display == "Dr. Beverly Crusher"
    assert (
        inst.requester.reference == "Practitioner/3ad0687e-f477-468c-afd5-fcc2bf897809"
    )
    assert (
        inst.requisition.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://bumc.org/requisitions"}
        ).valueUri
    )
    assert inst.requisition.value == "req12345"
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_servicerequest_3(base_settings):
    """No. 3 tests collection for ServiceRequest.
    Test File: servicerequest-example-colonoscopy-bx.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "servicerequest-example-colonoscopy-bx.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_3(inst2)


def impl_servicerequest_4(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2017-03-05"}
        ).valueDateTime
    )
    assert inst.code.coding[0].code == "73761001"
    assert inst.code.coding[0].display == "Colonoscopy (procedure)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Colonoscopy"
    assert inst.id == "colonoscopy"
    assert inst.identifier[0].value == "45678"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].display == "Dr Adam Careful"
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.requester.display == "Dr. Beverly Crusher"
    assert (
        inst.requester.reference == "Practitioner/3ad0687e-f477-468c-afd5-fcc2bf897809"
    )
    assert (
        inst.requisition.system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://bumc.org/requisitions"}
        ).valueUri
    )
    assert inst.requisition.value == "req12345"
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_servicerequest_4(base_settings):
    """No. 4 tests collection for ServiceRequest.
    Test File: servicerequest-example-colonoscopy.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-colonoscopy.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_4(inst2)


def impl_servicerequest_5(inst):
    assert inst.code.coding[0].code == "24627-2"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.text == "Chest CT"
    assert inst.id == "di"
    assert inst.intent == "original-order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-05-08T09:33:27+07:00"}
        ).valueDateTime
    )
    assert inst.reasonCode[0].text == "Check for metastatic disease"
    assert inst.requester.display == "Dr. Adam Careful"
    assert inst.requester.reference == "Practitioner/example"
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/dicom"
    assert inst.text.status == "generated"


def test_servicerequest_5(base_settings):
    """No. 5 tests collection for ServiceRequest.
    Test File: servicerequest-example-di.json
    """
    filename = base_settings["unittest_data_dir"] / "servicerequest-example-di.json"
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_5(inst2)


def impl_servicerequest_6(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2016-08-16"}
        ).valueDateTime
    )
    assert inst.category[0].coding[0].code == "311401005"
    assert inst.category[0].coding[0].display == "Patient education (procedure)"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.category[0].text == "Education"
    assert inst.code.coding[0].code == "48023004"
    assert (
        inst.code.coding[0].display
        == "Breast self-examination technique education (procedure)"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Health education - breast examination"
    assert inst.id == "education"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-08-16"}
        ).valueDateTime
    )
    assert inst.performer[0].display == "Pamela Educator, RN"
    assert inst.reasonCode[0].text == "early detection of breast mass"
    assert inst.requester.display == "Angela Care, MD"
    assert inst.status == "completed"
    assert inst.subject.display == "Jane Doe"
    assert inst.text.status == "generated"


def test_servicerequest_6(base_settings):
    """No. 6 tests collection for ServiceRequest.
    Test File: servicerequest-example-edu.json
    """
    filename = base_settings["unittest_data_dir"] / "servicerequest-example-edu.json"
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_6(inst2)


def impl_servicerequest_7(inst):
    assert inst.code.coding[0].code == "3024-7"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://loinc.org"}
        ).valueUri
    )
    assert inst.code.text == "Free T4"
    assert inst.id == "ft4"
    assert inst.intent == "reflex-order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-08-27T09:33:27+07:00"}
        ).valueDateTime
    )
    assert inst.requester.reference == "Practitioner/example"
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/pat2"
    assert inst.text.status == "generated"


def test_servicerequest_7(base_settings):
    """No. 7 tests collection for ServiceRequest.
    Test File: servicerequest-example-ft4.json
    """
    filename = base_settings["unittest_data_dir"] / "servicerequest-example-ft4.json"
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_7(inst2)


def impl_servicerequest_8(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2015-03-30"}
        ).valueDateTime
    )
    assert inst.code.coding[0].code == "25267002"
    assert (
        inst.code.coding[0].display == "Insertion of intracardiac pacemaker (procedure)"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Implant Pacemaker"
    assert inst.id == "example-implant"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].display == "Dr Cecil Surgeon"
    assert inst.performer[0].reference == "Practitioner/example"
    assert inst.reasonCode[0].text == "Bradycardia"
    assert inst.requester.display == "Dr. Beverly Crusher"
    assert (
        inst.requester.reference == "Practitioner/3ad0687e-f477-468c-afd5-fcc2bf897809"
    )
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_servicerequest_8(base_settings):
    """No. 8 tests collection for ServiceRequest.
    Test File: servicerequest-example-implant.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-implant.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_8(inst2)


def impl_servicerequest_9(inst):
    assert inst.code.coding[0].code == "LIPID"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://acme.org/tests"}
        ).valueUri
    )
    assert inst.code.text == "Lipid Panel"
    assert inst.contained[0].id == "fasting"
    assert inst.contained[1].id == "serum"
    assert inst.encounter.reference == "Encounter/example"
    assert inst.id == "lipid"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:1.3.4.5.6.7"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "PLAC"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Placer"
    assert inst.identifier[0].value == "2345234234234"
    assert inst.intent == "original-order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == "patient is afraid of needles"
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-05-02T16:16:00-07:00"}
        ).valueDateTime
    )
    assert inst.performer[0].reference == "Practitioner/f202"
    assert inst.reasonCode[0].coding[0].code == "V173"
    assert inst.reasonCode[0].coding[0].display == "Fam hx-ischem heart dis"
    assert (
        inst.reasonCode[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/sid/icd-9"}
        ).valueUri
    )
    assert inst.requester.reference == "Practitioner/example"
    assert inst.specimen[0].display == "Serum specimen"
    assert inst.specimen[0].reference == "#serum"
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/example"
    assert inst.supportingInfo[0].display == "Fasting status"
    assert inst.supportingInfo[0].reference == "#fasting"
    assert inst.text.status == "generated"


def test_servicerequest_9(base_settings):
    """No. 9 tests collection for ServiceRequest.
    Test File: servicerequest-example-lipid.json
    """
    filename = base_settings["unittest_data_dir"] / "servicerequest-example-lipid.json"
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_9(inst2)


def impl_servicerequest_10(inst):
    assert (
        inst.authoredOn
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-02-14"}
        ).valueDateTime
    )
    assert inst.basedOn[0].display == (
        "ServiceRequest for Myringotomy and insertion of tympanic " "ventilation tube"
    )
    assert inst.category[0].coding[0].code == "103696004"
    assert inst.category[0].coding[0].display == "Patient referral to specialist"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "172676009"
    assert (
        inst.code.coding[0].display
        == "Myringotomy and insertion of tympanic ventilation tube"
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Insertion of grommets"
    assert inst.encounter.display == "Beverly Waver's encounter on 2014-02-14"
    assert inst.id == "myringotomy"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://orionhealth.com/fhir/apps/referralids"}
        ).valueUri
    )
    assert inst.identifier[0].value == "ret4421"
    assert inst.intent == "order"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].authorString == "Serena Shrink"
    assert inst.note[0].text == (
        "In the past 2 years Beverly has had 6 instances of rt-sided "
        "Otitis media. She is     falling behind her peers at school,"
        " and displaying some learning difficulties."
    )
    assert (
        inst.note[0].time
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-02-14"}
        ).valueDateTime
    )
    assert (
        inst.occurrencePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-03-14"}
        ).valueDateTime
    )
    assert inst.performerType.coding[0].code == "ent"
    assert inst.performerType.coding[0].display == "ENT"
    assert (
        inst.performerType.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://orionhealth.com/fhir/apps/specialties"}
        ).valueUri
    )
    assert inst.performer[0].display == "Dr Dave"
    assert (
        inst.performer[0].reference
        == "https://fhir.orionhealth.com/blaze/fhir/Practitioner/76597"
    )
    assert inst.priority == "routine"
    assert inst.reasonCode[0].text == "For consideration of Grommets"
    assert inst.replaces[0].display == "prior ServiceRequest"
    assert inst.requester.display == "Serena Shrink"
    assert (
        inst.requester.reference
        == "https://fhir.orionhealth.com/blaze/fhir/Practitioner/77272"
    )
    assert inst.requisition.value == "1234"
    assert inst.status == "active"
    assert inst.subject.display == "Beverly Weaver"
    assert (
        inst.subject.reference
        == "https://fhir.orionhealth.com/blaze/fhir/Patient/77662"
    )
    assert inst.text.status == "generated"


def test_servicerequest_10(base_settings):
    """No. 10 tests collection for ServiceRequest.
    Test File: servicerequest-example-myringotomy.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-myringotomy.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_10(inst2)
