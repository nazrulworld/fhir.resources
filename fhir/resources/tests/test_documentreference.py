# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/DocumentReference
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import documentreference
from .conftest import ExternalValidatorModel


def impl_documentreference_1(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-03-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "CNVAnalysis_called"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://chat.fhir.org/user_uploads/10155/Hnv3LtumKn-1QjeyS2KVuw4R/CNVAnalysis_called.bed"
            }
        ).valueUrl
    )
    assert inst.description == (
        "CNVAnalysis_called: A sample Document Reference instance "
        "representing a BED file that may be used as input or output "
        "of a genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "CNVAnalysis-called"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11120"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.text.status == "generated"


def test_documentreference_1(base_settings):
    """No. 1 tests collection for DocumentReference.
    Test File: DocumentReference-CNVAnalysis_called.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-CNVAnalysis_called.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_1(inst2)


def impl_documentreference_2(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-03-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "SimpleVariantAnalysis_called"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://chat.fhir.org/user_uploads/10155/jQZWWKs4JO8ZfhfrbsCbbMUA/SimpleVariantAnalysis_called.bed"
            }
        ).valueUrl
    )
    assert inst.description == (
        "SimpleVariantAnalysis_called: A sample Document Reference "
        "instance representing a BED file that may be used as input "
        "or output of a genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "SimpleVariantAnalysis-called"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11118"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.text.status == "generated"


def test_documentreference_2(base_settings):
    """No. 2 tests collection for DocumentReference.
    Test File: DocumentReference-SimpleVariantAnalysis_called.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "DocumentReference-SimpleVariantAnalysis_called.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_2(inst2)


def impl_documentreference_3(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-03-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "WES_FullSequencedRegion_GRCh38"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUrl": "https://chat.fhir.org/user_uploads/10155/BILYJerATC59WlG15J316BEf/WES_FullSequencedRegion_GRCh38.bed"
            }
        ).valueUrl
    )
    assert inst.description == (
        "WES_FullSequencedRegion_GRCh38: A sample Document Reference "
        "instance representing a BED file that may be used as input "
        "or output of a genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "WES-FullSequencedRegion-GRCh38"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11117"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.text.status == "generated"


def test_documentreference_3(base_settings):
    """No. 3 tests collection for DocumentReference.
    Test File: DocumentReference-WES_FullSequencedRegion_GRCh38.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "DocumentReference-WES_FullSequencedRegion_GRCh38.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_3(inst2)


def impl_documentreference_4(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2019-03-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic BED File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11114"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a BED file"
        " that may be used as input or output of a genomic analysis "
        "pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicBEDfile"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11116"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.text.status == "generated"


def test_documentreference_4(base_settings):
    """No. 4 tests collection for DocumentReference.
    Test File: DocumentReference-genomicBEDfile.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicBEDfile.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_4(inst2)


def impl_documentreference_5(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:01:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11111"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a generic "
        "genomic file that may ber used as input or output of a "
        "genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFile1"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11111"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "Child Junior Doe"
    assert inst.subject.reference == "Patient/denovoChild"
    assert inst.text.status == "generated"


def test_documentreference_5(base_settings):
    """No. 5 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFile1.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicFile1.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_5(inst2)


def impl_documentreference_6(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:01:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11112"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a generic "
        "genomic file that may ber used as input or output of a "
        "genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFile2"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11112"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "Jane Doe"
    assert inst.subject.reference == "Patient/denovoMother"
    assert inst.text.status == "generated"


def test_documentreference_6(base_settings):
    """No. 6 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFile2.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicFile2.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_6(inst2)


def impl_documentreference_7(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:01:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11113"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a generic "
        "genomic file that may ber used as input or output of a "
        "genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFile3"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11113"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "John Doe"
    assert inst.subject.reference == "Patient/denovoFather"
    assert inst.text.status == "generated"


def test_documentreference_7(base_settings):
    """No. 7 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFile3.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicFile3.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_7(inst2)


def impl_documentreference_8(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11114"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a generic "
        "genomic file that may ber used as input or output of a "
        "genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFile4"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11114"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "Child Junior Doe"
    assert inst.subject.reference == "Patient/denovoChild"
    assert inst.text.status == "generated"


def test_documentreference_8(base_settings):
    """No. 8 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFile4.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicFile4.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_8(inst2)


def impl_documentreference_9(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:01:01+01:00"}
        ).valueDateTime
    )
    assert inst.content[0].attachment.title == "Sample Genomic File"
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11113"}
        ).valueUrl
    )
    assert inst.description == (
        "A sample Document Reference instance representing a generic "
        "genomic file that may ber used as input or output of a "
        "genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFileFather"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "111110"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "John Doe"
    assert inst.subject.reference == "Patient/father"
    assert inst.text.status == "generated"


def test_documentreference_9(base_settings):
    """No. 9 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFileFather.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "DocumentReference-genomicFileFather.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_9(inst2)


def impl_documentreference_10(inst):
    assert (
        inst.content[0].attachment.creation
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2021-01-01T01:02:01+01:00"}
        ).valueDateTime
    )
    assert (
        inst.content[0].attachment.title == "Combined VCF File of a Proband and Parents"
    )
    assert (
        inst.content[0].attachment.url
        == ExternalValidatorModel.model_validate(
            {"valueUrl": "http://www.somesystemabc.net/identifiers/files/11115"}
        ).valueUrl
    )
    assert inst.description == (
        "Combined VCF file of a Proband and Parents that may be used "
        "as input or output of a genomic analysis pipeline."
    )
    assert inst.docStatus == "preliminary"
    assert inst.id == "genomicFileGroupAsSubject"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.somesystemabc.net/identifiers/files"}
        ).valueUri
    )
    assert inst.identifier[0].value == "11115"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.securityLabel[0].coding[0].code == "R"
    assert inst.securityLabel[0].coding[0].display == "Restricted"
    assert (
        inst.securityLabel[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-Confidentiality"}
        ).valueUri
    )
    assert inst.status == "current"
    assert inst.subject.display == "Denovo mutation study members"
    assert inst.subject.reference == "Group/groupDenovoFamily"
    assert inst.text.status == "generated"


def test_documentreference_10(base_settings):
    """No. 10 tests collection for DocumentReference.
    Test File: DocumentReference-genomicFileGroupAsSubject.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "DocumentReference-genomicFileGroupAsSubject.json"
    )
    inst = documentreference.DocumentReference.model_validate_json(
        filename.read_bytes()
    )
    assert "DocumentReference" == inst.get_resource_type()

    impl_documentreference_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "DocumentReference" == data["resourceType"]

    inst2 = documentreference.DocumentReference(**data)
    impl_documentreference_10(inst2)
