# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ServiceRequest
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import servicerequest
from .conftest import ExternalValidatorModel


def impl_servicerequest_1(inst):
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicSRFather"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111117"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/father"
    assert inst.text.status == "generated"


def test_servicerequest_1(base_settings):
    """No. 1 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicSRFather.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "ServiceRequest-genomicSRFather.json"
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
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicSRMother"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111116"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/mother"
    assert inst.text.status == "generated"


def test_servicerequest_2(base_settings):
    """No. 2 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicSRMother.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "ServiceRequest-genomicSRMother.json"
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
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicSRProband"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111115"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/proband"
    assert inst.text.status == "generated"


def test_servicerequest_3(base_settings):
    """No. 3 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicSRProband.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "ServiceRequest-genomicSRProband.json"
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
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicServiceRequest"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111111"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/denovoChild"
    assert inst.text.status == "generated"


def test_servicerequest_4(base_settings):
    """No. 4 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicServiceRequest.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "ServiceRequest-genomicServiceRequest.json"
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
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/genomicEncounter"
    assert inst.id == "genomicServiceRequest2"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111112"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/genomicPatient"
    assert inst.text.status == "generated"


def test_servicerequest_5(base_settings):
    """No. 5 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicServiceRequest2.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "ServiceRequest-genomicServiceRequest2.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_5(inst2)


def impl_servicerequest_6(inst):
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicServiceRequest3"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111113"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/denovoMother"
    assert inst.text.status == "generated"


def test_servicerequest_6(base_settings):
    """No. 6 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicServiceRequest3.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "ServiceRequest-genomicServiceRequest3.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_6(inst2)


def impl_servicerequest_7(inst):
    assert inst.code.concept.coding[0].code == "3981005"
    assert (
        inst.code.concept.coding[0].display
        == "Carrier detection, molecular genetics (procedure)"
    )
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/denovoEncounter"
    assert inst.id == "genomicServiceRequest4"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/serviceRequests"}
        ).valueUri
    )
    assert inst.identifier[0].type.coding[0].code == "LACSN"
    assert (
        inst.identifier[0].type.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0203"}
        ).valueUri
    )
    assert inst.identifier[0].type.text == "Laboratory Accession ID"
    assert inst.identifier[0].value == "111111114"
    assert inst.intent == "plan"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "active"
    assert inst.subject.reference == "Patient/denovoFather"
    assert inst.text.status == "generated"


def test_servicerequest_7(base_settings):
    """No. 7 tests collection for ServiceRequest.
    Test File: ServiceRequest-genomicServiceRequest4.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "ServiceRequest-genomicServiceRequest4.json"
    )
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
            {"valueDateTime": "2017-03-05"}
        ).valueDateTime
    )
    assert inst.basedOn[0].display == "Maternity care plan"
    assert inst.basedOn[0].reference == "CarePlan/preg"
    assert inst.code.concept.coding[0].code == "62013009"
    assert inst.code.concept.coding[0].display == "Ambulating patient (procedure)"
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.concept.text == "Ambulation"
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
    assert inst.reason[0].reference.display == "Blood Pressure"
    assert inst.reason[0].reference.reference == "Observation/blood-pressure"
    assert inst.requester.display == "Dr. Beverly Crusher"
    assert (
        inst.requester.reference == "Practitioner/3ad0687e-f477-468c-afd5-fcc2bf897809"
    )
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_servicerequest_8(base_settings):
    """No. 8 tests collection for ServiceRequest.
    Test File: servicerequest-example-ambulation.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-ambulation.json"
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
    assert inst.code.concept.text == "Appendectomy"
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


def test_servicerequest_9(base_settings):
    """No. 9 tests collection for ServiceRequest.
    Test File: servicerequest-example-appendectomy.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "servicerequest-example-appendectomy.json"
    )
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
            {"valueDateTime": "2017-03-05"}
        ).valueDateTime
    )
    assert inst.code.concept.coding[0].code == "76164006"
    assert inst.code.concept.coding[0].display == "Biopsy of colon (procedure)"
    assert (
        inst.code.concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.concept.text == "Biopsy of colon"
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


def test_servicerequest_10(base_settings):
    """No. 10 tests collection for ServiceRequest.
    Test File: servicerequest-example-colonoscopy-bx.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "servicerequest-example-colonoscopy-bx.json"
    )
    inst = servicerequest.ServiceRequest.model_validate_json(filename.read_bytes())
    assert "ServiceRequest" == inst.get_resource_type()

    impl_servicerequest_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ServiceRequest" == data["resourceType"]

    inst2 = servicerequest.ServiceRequest(**data)
    impl_servicerequest_10(inst2)
