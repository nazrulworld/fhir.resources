# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/MolecularSequence
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import molecularsequence
from .conftest import ExternalValidatorModel


def impl_molecularsequence_1(inst):
    assert inst.coordinateSystem == 0
    assert inst.id == "coord-0-base"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.observedSeq == "ACATGGTAGC"
    assert inst.referenceSeq.referenceSeqString == "ACGTAGTC"
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 8
    assert inst.referenceSeq.windowStart == 0
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].cigar == "3I"
    assert inst.variant[0].end == 2
    assert inst.variant[0].observedAllele == "ATG"
    assert inst.variant[0].referenceAllele == "-"
    assert inst.variant[0].start == 2
    assert inst.variant[1].cigar == "1M"
    assert inst.variant[1].end == 5
    assert inst.variant[1].observedAllele == "T"
    assert inst.variant[1].referenceAllele == "A"
    assert inst.variant[1].start == 4
    assert inst.variant[2].cigar == "1D"
    assert inst.variant[2].end == 7
    assert inst.variant[2].observedAllele == "-"
    assert inst.variant[2].referenceAllele == "T"
    assert inst.variant[2].start == 6


def test_molecularsequence_1(base_settings):
    """No. 1 tests collection for MolecularSequence.
    Test File: coord-0base-example.json
    """
    filename = base_settings["unittest_data_dir"] / "coord-0base-example.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_1(inst2)


def impl_molecularsequence_2(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "coord-1-base"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.observedSeq == "ACATGGTAGC"
    assert inst.referenceSeq.referenceSeqString == "ACGTAGTC"
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 8
    assert inst.referenceSeq.windowStart == 1
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].cigar == "3I"
    assert inst.variant[0].end == 3
    assert inst.variant[0].observedAllele == "ATG"
    assert inst.variant[0].referenceAllele == "-"
    assert inst.variant[0].start == 2
    assert inst.variant[1].cigar == "3I"
    assert inst.variant[1].end == 5
    assert inst.variant[1].observedAllele == "T"
    assert inst.variant[1].referenceAllele == "A"
    assert inst.variant[1].start == 5
    assert inst.variant[2].cigar == "1D"
    assert inst.variant[2].end == 7
    assert inst.variant[2].observedAllele == "-"
    assert inst.variant[2].referenceAllele == "T"
    assert inst.variant[2].start == 7


def test_molecularsequence_2(base_settings):
    """No. 2 tests collection for MolecularSequence.
    Test File: coord-1base-example.json
    """
    filename = base_settings["unittest_data_dir"] / "coord-1base-example.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_2(inst2)


def impl_molecularsequence_3(inst):
    assert inst.coordinateSystem == 0
    assert inst.id == "example"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/example"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NC_000009.11"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 22125510
    assert inst.referenceSeq.windowStart == 22125500
    assert inst.repository[0].name == "GA4GH API"
    assert inst.repository[0].type == "openapi"
    assert (
        inst.repository[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://grch37.rest.ensembl.org/ga4gh/variants/3:rs1333049?content-type=application/json"
            }
        ).valueUri
    )
    assert inst.repository[0].variantsetId == "3:rs1333049"
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].end == 22125504
    assert inst.variant[0].observedAllele == "C"
    assert inst.variant[0].referenceAllele == "G"
    assert inst.variant[0].start == 22125503


def test_molecularsequence_3(base_settings):
    """No. 3 tests collection for MolecularSequence.
    Test File: molecularsequence-example.json
    """
    filename = base_settings["unittest_data_dir"] / "molecularsequence-example.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_3(inst2)


def impl_molecularsequence_4(inst):
    assert inst.coordinateSystem == 1
    assert inst.device.display == "12 lead EKG Device Metric"
    assert inst.id == "sequence-complex-variant"
    assert inst.identifier[0].use == "official"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer.display == "HL7"
    assert inst.performer.reference == "Organization/hl7"
    assert float(inst.quantity.value) == float(25)
    assert inst.readCoverage == 1
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NC_000002.12"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 128273754
    assert inst.referenceSeq.windowStart == 128273724
    assert inst.repository[0].datasetId == "Ensembl"
    assert inst.repository[0].readsetId == "v1beta2"
    assert inst.repository[0].type == "other"
    assert inst.specimen.display == "Molecular Specimen ID: MLD45-Z4-1234"
    assert inst.specimen.reference == "Specimen/genetics-example1-somatic"
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].cigar == "3M1D4M6N2M"
    assert inst.variant[0].end == 128273736
    assert inst.variant[0].observedAllele == "CTCATTGT"
    assert inst.variant[0].referenceAllele == "CTCCATTGCATGCGTT"
    assert inst.variant[0].start == 128273724


def test_molecularsequence_4(base_settings):
    """No. 4 tests collection for MolecularSequence.
    Test File: sequence-complex-variant.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-complex-variant.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_4(inst2)


def impl_molecularsequence_5(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "example-TPMT-one"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.observedSeq == "T-C-C-C-A-C-C-C"
    assert inst.patient.reference == "Patient/example"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NT_007592.15"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 18143955
    assert inst.referenceSeq.windowStart == 18130918
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].end == 18139214
    assert inst.variant[0].observedAllele == "A"
    assert inst.variant[0].referenceAllele == "G"
    assert inst.variant[0].start == 18139214


def test_molecularsequence_5(base_settings):
    """No. 5 tests collection for MolecularSequence.
    Test File: sequence-example-TPMT-one.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-example-TPMT-one.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_5(inst2)


def impl_molecularsequence_6(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "example-TPMT-two"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.observedSeq == "T-C-T-C-G-C-C-C"
    assert inst.patient.reference == "Patient/example"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NT_007592.15"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 18143955
    assert inst.referenceSeq.windowStart == 18130918
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].end == 18131012
    assert inst.variant[0].observedAllele == "T"
    assert inst.variant[0].referenceAllele == "C"
    assert inst.variant[0].start == 18131012


def test_molecularsequence_6(base_settings):
    """No. 6 tests collection for MolecularSequence.
    Test File: sequence-example-TPMT-two.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-example-TPMT-two.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_6(inst2)


def impl_molecularsequence_7(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "fda-vcf-comparison"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/example"
    assert inst.quality[0].end == 101770080
    assert float(inst.quality[0].fScore) == float(0.9823)
    assert float(inst.quality[0].gtFP) == float(2186)
    assert inst.quality[0].method.coding[0].code == "app-BqB9XZ8006ZZ2g5KzGXP3fpq"
    assert (
        inst.quality[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/apps/"}
        ).valueUri
    )
    assert inst.quality[0].method.text == "VCF Comparison"
    assert float(inst.quality[0].precision) == float(0.9885)
    assert float(inst.quality[0].queryFP) == float(1507)
    assert float(inst.quality[0].score.value) == float(5.0)
    assert (
        inst.quality[0].standardSequence.coding[0].code
        == "file-BkZxBZ00bpJVk2q6x43b1YBx"
    )
    assert (
        inst.quality[0].standardSequence.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/files/"}
        ).valueUri
    )
    assert inst.quality[0].start == 10453
    assert float(inst.quality[0].truthFN) == float(3168)
    assert float(inst.quality[0].truthTP) == float(129481)
    assert inst.quality[0].type == "unknown"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NC_000001.11"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 101770080
    assert inst.referenceSeq.windowStart == 10453
    assert inst.repository[0].name == "FDA"
    assert inst.repository[0].type == "login"
    assert (
        inst.repository[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/comparisons/1850"}
        ).valueUri
    )
    assert inst.text.status == "generated"
    assert inst.variant[0].end == 13117
    assert inst.variant[0].observedAllele == "T"
    assert inst.variant[0].referenceAllele == "G"
    assert inst.variant[0].start == 13116


def test_molecularsequence_7(base_settings):
    """No. 7 tests collection for MolecularSequence.
    Test File: sequence-example-fda-comparisons.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "sequence-example-fda-comparisons.json"
    )
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_7(inst2)


def impl_molecularsequence_8(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "fda-vcfeval-comparison"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/example"
    assert inst.quality[0].end == 101770080
    assert float(inst.quality[0].gtFP) == float(2186)
    assert inst.quality[0].method.coding[0].code == "app-BxfGF8j02pBZzZxbzZxP725P"
    assert (
        inst.quality[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/apps/"}
        ).valueUri
    )
    assert inst.quality[0].method.text == "Vcfeval + Hap.py Comparison"
    assert float(inst.quality[0].precision) == float(0.428005)
    assert float(inst.quality[0].queryFP) == float(10670)
    assert float(inst.quality[0].recall) == float(0.752111)
    assert (
        inst.quality[0].standardSequence.coding[0].code
        == "file-BkZxBZ00bpJVk2q6x43b1YBx"
    )
    assert (
        inst.quality[0].standardSequence.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/files/"}
        ).valueUri
    )
    assert inst.quality[0].start == 10453
    assert float(inst.quality[0].truthFN) == float(2554)
    assert float(inst.quality[0].truthTP) == float(7749)
    assert inst.quality[0].type == "indel"
    assert inst.quality[1].end == 101770080
    assert float(inst.quality[1].gtFP) == float(493)
    assert inst.quality[1].method.coding[0].code == "app-BxfGF8j02pBZzZxbzZxP725P"
    assert (
        inst.quality[1].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/apps/"}
        ).valueUri
    )
    assert inst.quality[1].method.text == "Vcfeval + Hap.py Comparison"
    assert float(inst.quality[1].precision) == float(0.808602)
    assert float(inst.quality[1].queryFP) == float(21744)
    assert float(inst.quality[1].recall) == float(0.986642)
    assert (
        inst.quality[1].standardSequence.coding[0].code
        == "file-BkZxBZ00bpJVk2q6x43b1YBx"
    )
    assert (
        inst.quality[1].standardSequence.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/files/"}
        ).valueUri
    )
    assert inst.quality[1].start == 10453
    assert float(inst.quality[1].truthFN) == float(1247)
    assert float(inst.quality[1].truthTP) == float(92106)
    assert inst.quality[1].type == "snp"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NC_000001.11"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 101770080
    assert inst.referenceSeq.windowStart == 10453
    assert inst.repository[0].name == "FDA"
    assert inst.repository[0].type == "login"
    assert (
        inst.repository[0].url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/jobs/job-ByxYPx809jFVy21KJG74Jg3Y"}
        ).valueUri
    )
    assert inst.text.status == "generated"
    assert inst.variant[0].end == 13117
    assert inst.variant[0].observedAllele == "T"
    assert inst.variant[0].referenceAllele == "G"
    assert inst.variant[0].start == 13116


def test_molecularsequence_8(base_settings):
    """No. 8 tests collection for MolecularSequence.
    Test File: sequence-example-fda-vcfeval.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-example-fda-vcfeval.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_8(inst2)


def impl_molecularsequence_9(inst):
    assert inst.coordinateSystem == 1
    assert inst.id == "fda-example"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/example"
    assert inst.quality[0].end == 101770080
    assert float(inst.quality[0].fScore) == float(0.545551)
    assert float(inst.quality[0].gtFP) == float(2186)
    assert inst.quality[0].method.coding[0].code == "job-ByxYPx809jFVy21KJG74Jg3Y"
    assert (
        inst.quality[0].method.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/jobs/"}
        ).valueUri
    )
    assert inst.quality[0].method.text == "Vcfeval + Hap.py Comparison"
    assert float(inst.quality[0].precision) == float(0.428005)
    assert float(inst.quality[0].queryFP) == float(10670)
    assert float(inst.quality[0].queryTP) == float(7984)
    assert float(inst.quality[0].recall) == float(0.752111)
    assert (
        inst.quality[0].standardSequence.coding[0].code
        == "file-Bk50V4Q0qVb65P0v2VPbfYPZ"
    )
    assert (
        inst.quality[0].standardSequence.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "https://precision.fda.gov/files/"}
        ).valueUri
    )
    assert inst.quality[0].start == 10453
    assert float(inst.quality[0].truthFN) == float(2554)
    assert float(inst.quality[0].truthTP) == float(7749)
    assert inst.quality[0].type == "snp"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NC_000001.11"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 101770080
    assert inst.referenceSeq.windowStart == 10453
    assert inst.repository[0].name == "FDA"
    assert inst.repository[0].type == "login"
    assert (
        inst.repository[0].url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://precision.fda.gov/files/file-Bx37ZK009P4bX5g3qjkFZV38"
            }
        ).valueUri
    )
    assert inst.repository[0].variantsetId == "file-Bx37ZK009P4bX5g3qjkFZV38"
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].end == 13117
    assert inst.variant[0].observedAllele == "T"
    assert inst.variant[0].referenceAllele == "G"
    assert inst.variant[0].start == 13116


def test_molecularsequence_9(base_settings):
    """No. 9 tests collection for MolecularSequence.
    Test File: sequence-example-fda.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-example-fda.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_9(inst2)


def impl_molecularsequence_10(inst):
    assert inst.coordinateSystem == 0
    assert inst.id == "example-pgx-1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.patient.reference == "Patient/example"
    assert inst.referenceSeq.orientation == "sense"
    assert inst.referenceSeq.referenceSeqId.coding[0].code == "NG_007726.3"
    assert (
        inst.referenceSeq.referenceSeqId.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://www.ncbi.nlm.nih.gov/nuccore"}
        ).valueUri
    )
    assert inst.referenceSeq.strand == "watson"
    assert inst.referenceSeq.windowEnd == 55227980
    assert inst.referenceSeq.windowStart == 55227970
    assert inst.text.status == "generated"
    assert inst.type == "dna"
    assert inst.variant[0].end == 55227977
    assert inst.variant[0].observedAllele == "G"
    assert inst.variant[0].referenceAllele == "T"
    assert inst.variant[0].start == 55227976
    assert inst.variant[0].variantPointer.display == "Target Haplotype Observation"
    assert inst.variant[0].variantPointer.reference == "Observation/example-haplotype1"


def test_molecularsequence_10(base_settings):
    """No. 10 tests collection for MolecularSequence.
    Test File: sequence-example-pgx-1.json
    """
    filename = base_settings["unittest_data_dir"] / "sequence-example-pgx-1.json"
    inst = molecularsequence.MolecularSequence.model_validate_json(
        filename.read_bytes()
    )
    assert "MolecularSequence" == inst.get_resource_type()

    impl_molecularsequence_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "MolecularSequence" == data["resourceType"]

    inst2 = molecularsequence.MolecularSequence(**data)
    impl_molecularsequence_10(inst2)
