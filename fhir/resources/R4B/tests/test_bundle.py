# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Bundle
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import bundle
from .conftest import ExternalValidatorModel


def impl_bundle_1(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://example.com/base/DiagnosticReport/comprehensive-bone-marrow-report"
            }
        ).valueUri
    )
    assert inst.entry[0].resource.id == "comprehensive-bone-marrow-report"
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o1"}
        ).valueUri
    )
    assert inst.entry[1].resource.id == "o1"
    assert (
        inst.entry[2].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o2"}
        ).valueUri
    )
    assert inst.entry[2].resource.id == "o2"
    assert (
        inst.entry[3].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o3"}
        ).valueUri
    )
    assert inst.entry[3].resource.id == "o3"
    assert (
        inst.entry[4].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o4"}
        ).valueUri
    )
    assert inst.entry[4].resource.id == "o4"
    assert (
        inst.entry[5].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o5"}
        ).valueUri
    )
    assert inst.entry[5].resource.id == "o5"
    assert (
        inst.entry[6].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o6"}
        ).valueUri
    )
    assert inst.entry[6].resource.id == "o6"
    assert (
        inst.entry[7].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o7"}
        ).valueUri
    )
    assert inst.entry[7].resource.id == "o7"
    assert (
        inst.entry[8].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o8"}
        ).valueUri
    )
    assert inst.entry[8].resource.id == "o8"
    assert (
        inst.entry[9].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/o9"}
        ).valueUri
    )
    assert inst.entry[9].resource.id == "o9"
    assert inst.id == "comprehensive-bone-marrow-report"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "collection"


def test_bundle_1(base_settings):
    """No. 1 tests collection for Bundle.
    Test File: bundle-comprehensive-bone-marrow-report.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "bundle-comprehensive-bone-marrow-report.json"
    )
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_1(inst2)


def impl_bundle_2(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/DiagnosticReport/dg2"}
        ).valueUri
    )
    assert inst.entry[0].resource.id == "dg2"
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/FamilyMemberHistory/f1-genetics"}
        ).valueUri
    )
    assert inst.entry[1].resource.id == "f1-genetics"
    assert inst.id == "dg2"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "collection"


def test_bundle_2(base_settings):
    """No. 2 tests collection for Bundle.
    Test File: bundle-dg2.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-dg2.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_2(inst2)


def impl_bundle_3(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/MedicationRequest/3123"}
        ).valueUri
    )
    assert inst.entry[0].resource.id == "3123"
    assert inst.entry[0].search.mode == "match"
    assert float(inst.entry[0].search.score) == float(1)
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Medication/example"}
        ).valueUri
    )
    assert inst.entry[1].resource.id == "example"
    assert inst.entry[1].search.mode == "include"
    assert inst.id == "bundle-example"
    assert inst.link[0].relation == "self"
    assert (
        inst.link[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://example.com/base/MedicationRequest?patient=347&_include=MedicationRequest.medication&_count=2"
            }
        ).valueUri
    )
    assert inst.link[1].relation == "next"
    assert (
        inst.link[1].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://example.com/base/MedicationRequest?patient=347&searchId=ff15fd40-ff71-4b48-b366-09c706bed9d0&page=2"
            }
        ).valueUri
    )
    assert (
        inst.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2014-08-18T01:43:30Z"}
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
    assert inst.total == 3
    assert inst.type == "searchset"


def test_bundle_3(base_settings):
    """No. 3 tests collection for Bundle.
    Test File: bundle-example.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-example.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_3(inst2)


def impl_bundle_4(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:b0a4b18e-94e7-4b1b-8031-c7ae4bdd8db9"}
        ).valueUri
    )
    assert inst.entry[0].request.method == "POST"
    assert (
        inst.entry[0].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "DiagnosticReport"}
        ).valueUri
    )
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:8200dab6-18a2-4550-b913-a7db480c0804"}
        ).valueUri
    )
    assert inst.entry[1].request.method == "POST"
    assert (
        inst.entry[1].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[2].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:7c393185-f15c-45bc-a714-c0fdbea32675"}
        ).valueUri
    )
    assert inst.entry[2].request.method == "POST"
    assert (
        inst.entry[2].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[3].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:65c85f14-c3a0-4b72-818f-820e04fcc621"}
        ).valueUri
    )
    assert inst.entry[3].request.method == "POST"
    assert (
        inst.entry[3].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[4].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:fbba9fe7-0ece-4ec1-9233-a437a8d242a0"}
        ).valueUri
    )
    assert inst.entry[4].request.method == "POST"
    assert (
        inst.entry[4].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[5].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:cbabf93e-1b4b-46f2-ba1e-d84862670670"}
        ).valueUri
    )
    assert inst.entry[5].request.method == "POST"
    assert (
        inst.entry[5].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[6].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:c233ad3d-1572-48d6-93da-0a583535e138"}
        ).valueUri
    )
    assert inst.entry[6].request.method == "POST"
    assert (
        inst.entry[6].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[7].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:05fa52d7-5c67-460a-8722-d3460b24d6fe"}
        ).valueUri
    )
    assert inst.entry[7].request.method == "POST"
    assert (
        inst.entry[7].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[8].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:db69e549-6267-4777-b4b9-8813f3329309"}
        ).valueUri
    )
    assert inst.entry[8].request.method == "POST"
    assert (
        inst.entry[8].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert (
        inst.entry[9].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:bb55c2bc-5ad2-4bc1-8ff3-c407d06b12d0"}
        ).valueUri
    )
    assert inst.entry[9].request.method == "POST"
    assert (
        inst.entry[9].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "MolecularSequence"}
        ).valueUri
    )
    assert inst.id == "hla-1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "transaction"


def test_bundle_4(base_settings):
    """No. 4 tests collection for Bundle.
    Test File: bundle-hla-1.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-hla-1.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_4(inst2)


def impl_bundle_5(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/DiagnosticReport/lipids"}
        ).valueUri
    )
    assert inst.entry[0].resource.id == "lipids"
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/cholesterol"}
        ).valueUri
    )
    assert inst.entry[1].resource.id == "cholesterol"
    assert (
        inst.entry[2].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/triglyceride"}
        ).valueUri
    )
    assert inst.entry[2].resource.id == "triglyceride"
    assert (
        inst.entry[3].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/hdlcholesterol"}
        ).valueUri
    )
    assert inst.entry[3].resource.id == "hdlcholesterol"
    assert (
        inst.entry[4].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://example.com/base/Observation/ldlcholesterol"}
        ).valueUri
    )
    assert inst.entry[4].resource.id == "ldlcholesterol"
    assert inst.id == "lipids"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "collection"


def test_bundle_5(base_settings):
    """No. 5 tests collection for Bundle.
    Test File: bundle-lipids.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-lipids.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_5(inst2)


def impl_bundle_6(inst):
    assert (
        inst.entry[0].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Patient/23"}
        ).valueUri
    )
    assert inst.entry[0].resource.id == "23"
    assert (
        inst.entry[1].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:uuid:04121321-4af5-424c-a0e1-ed3aab1c349d"}
        ).valueUri
    )
    assert (
        inst.entry[2].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Observation/123"}
        ).valueUri
    )
    assert inst.entry[2].resource.id == "123"
    assert (
        inst.entry[3].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Observation/124"}
        ).valueUri
    )
    assert inst.entry[3].resource.id == "124"
    assert (
        inst.entry[4].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Observation/12"}
        ).valueUri
    )
    assert inst.entry[4].resource.id == "12"
    assert (
        inst.entry[5].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Observation/14"}
        ).valueUri
    )
    assert inst.entry[5].resource.id == "14"
    assert (
        inst.entry[6].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir-2/Observation/14"}
        ).valueUri
    )
    assert inst.entry[6].resource.id == "14"
    assert (
        inst.entry[7].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Patient/45"}
        ).valueUri
    )
    assert inst.entry[7].resource.id == "45"
    assert inst.entry[7].resource.meta.versionId == "1"
    assert (
        inst.entry[8].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Patient/45"}
        ).valueUri
    )
    assert inst.entry[8].resource.id == "45"
    assert inst.entry[8].resource.meta.versionId == "2"
    assert (
        inst.entry[9].fullUrl
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://example.org/fhir/Observation/47"}
        ).valueUri
    )
    assert inst.entry[9].resource.id == "47"
    assert inst.id == "bundle-references"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "collection"


def test_bundle_6(base_settings):
    """No. 6 tests collection for Bundle.
    Test File: bundle-references.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-references.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_6(inst2)


def impl_bundle_7(inst):
    assert inst.entry[0].request.method == "GET"
    assert (
        inst.entry[0].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/Patient/example"}
        ).valueUri
    )
    assert inst.entry[1].request.method == "GET"
    assert (
        inst.entry[1].request.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "/MedicationStatement?patient=example&_list=$current-medications"
            }
        ).valueUri
    )
    assert inst.entry[2].request.method == "GET"
    assert (
        inst.entry[2].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/AllergyIntolerance?patient=example&_list=$current-allergies"}
        ).valueUri
    )
    assert inst.entry[3].request.method == "GET"
    assert (
        inst.entry[3].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/Condition?patient=example&_list=$current-problems"}
        ).valueUri
    )
    assert inst.entry[4].request.method == "GET"
    assert (
        inst.entry[4].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/MedicationStatement?patient=example&notgiven:not=true"}
        ).valueUri
    )
    assert inst.id == "bundle-request-medsallergies"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "batch"


def test_bundle_7(base_settings):
    """No. 7 tests collection for Bundle.
    Test File: bundle-request-medsallergies.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-request-medsallergies.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_7(inst2)


def impl_bundle_8(inst):
    assert inst.entry[0].request.method == "GET"
    assert (
        inst.entry[0].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/Patient/example"}
        ).valueUri
    )
    assert inst.entry[1].request.method == "GET"
    assert (
        inst.entry[1].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/Condition?patient=example"}
        ).valueUri
    )
    assert inst.entry[2].request.method == "GET"
    assert (
        inst.entry[2].request.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "/MedicationStatement?patient=example"}
        ).valueUri
    )
    assert inst.entry[3].request.method == "GET"
    assert (
        inst.entry[3].request.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "/Observation?patient=example&code=http://loinc.org|55284-4&date=ge2015-01-01"
            }
        ).valueUri
    )
    assert inst.id == "bundle-request-simplesummary"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "batch"


def test_bundle_8(base_settings):
    """No. 8 tests collection for Bundle.
    Test File: bundle-request-simplesummary.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-request-simplesummary.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_8(inst2)


def impl_bundle_9(inst):
    assert inst.entry[0].resource.id == "example"
    assert (
        inst.entry[0].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.715Z"}
        ).valueInstant
    )
    assert inst.entry[0].resource.meta.versionId == "1"
    assert inst.entry[0].response.etag == "W/1"
    assert (
        inst.entry[0].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[0].response.status == "200"
    assert inst.entry[1].resource.id == "5bdf95d0-24a6-4024-95f5-d546fb479b"
    assert (
        inst.entry[1].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:16.086Z"}
        ).valueInstant
    )
    assert inst.entry[1].response.etag == "W/1"
    assert (
        inst.entry[1].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[1].response.status == "200"
    assert inst.entry[2].resource.id == "0c11a91c-3638-4d58-8cf1-40e60f43c6"
    assert (
        inst.entry[2].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:16.209Z"}
        ).valueInstant
    )
    assert inst.entry[2].response.etag == "W/1"
    assert (
        inst.entry[2].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[2].response.status == "200"
    assert inst.entry[3].resource.id == "19f0fa29-f8fe-4b07-b035-f488893f06"
    assert (
        inst.entry[3].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:16.279Z"}
        ).valueInstant
    )
    assert inst.entry[3].response.etag == "W/1"
    assert (
        inst.entry[3].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[3].response.status == "200"
    assert inst.entry[4].resource.id == "dff8ab42-33f9-42ec-88c5-83d3f05323"
    assert (
        inst.entry[4].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:16.351Z"}
        ).valueInstant
    )
    assert inst.entry[4].response.etag == "W/1"
    assert (
        inst.entry[4].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[4].response.status == "200"
    assert inst.id == "bundle-response-medsallergies"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "batch-response"


def test_bundle_9(base_settings):
    """No. 9 tests collection for Bundle.
    Test File: bundle-response-medsallergies.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-response-medsallergies.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_9(inst2)


def impl_bundle_10(inst):
    assert inst.entry[0].resource.id == "example"
    assert (
        inst.entry[0].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.715Z"}
        ).valueInstant
    )
    assert inst.entry[0].resource.meta.versionId == "1"
    assert inst.entry[0].response.etag == "W/1"
    assert (
        inst.entry[0].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[0].response.status == "200"
    assert inst.entry[1].resource.id == "2c2fb771-6c4b-4df8-89b2-47a1178e7c"
    assert (
        inst.entry[1].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:49.445Z"}
        ).valueInstant
    )
    assert inst.entry[1].response.etag == "W/1"
    assert (
        inst.entry[1].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[1].response.status == "200"
    assert inst.entry[2].resource.id == "86846953-60dd-47ba-b37a-7e7d7e3312"
    assert (
        inst.entry[2].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:49.476Z"}
        ).valueInstant
    )
    assert inst.entry[2].response.etag == "W/1"
    assert (
        inst.entry[2].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[2].response.status == "200"
    assert inst.entry[3].resource.id == "4bafe9c4-ba53-4d7b-89d0-d92ee0859a"
    assert (
        inst.entry[3].resource.meta.lastUpdated
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T05:42:49.498Z"}
        ).valueInstant
    )
    assert inst.entry[3].response.etag == "W/1"
    assert (
        inst.entry[3].response.lastModified
        == ExternalValidatorModel.model_validate(
            {"valueInstant": "2018-11-12T03:35:20.717Z"}
        ).valueInstant
    )
    assert inst.entry[3].response.status == "200"
    assert inst.id == "bundle-response-simplesummary"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.type == "batch-response"


def test_bundle_10(base_settings):
    """No. 10 tests collection for Bundle.
    Test File: bundle-response-simplesummary.json
    """
    filename = base_settings["unittest_data_dir"] / "bundle-response-simplesummary.json"
    inst = bundle.Bundle.model_validate_json(filename.read_bytes())
    assert "Bundle" == inst.get_resource_type()

    impl_bundle_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Bundle" == data["resourceType"]

    inst2 = bundle.Bundle(**data)
    impl_bundle_10(inst2)
