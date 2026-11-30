# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ConceptMap
Release: R4B
Version: 4.3.0
Build ID: c475c22
Last updated: 2022-05-28T12:47:40.239+10:00
"""
from .. import conceptmap
from .conftest import ExternalValidatorModel


def impl_conceptmap_1(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "postal"
    assert inst.group[0].element[0].target[0].code == "PST"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "physical"
    assert inst.group[0].element[1].target[0].code == "PHYS"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/address-type"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-AddressUse"}
        ).valueUri
    )
    assert inst.id == "cm-address-type-v3"
    assert inst.name == "v3.AddressType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/address-type"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for AddressType"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-type-v3"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_1(base_settings):
    """No. 1 tests collection for ConceptMap.
    Test File: cm-address-type-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-address-type-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_1(inst2)


def impl_conceptmap_2(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "O"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "C"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "BA"
    assert inst.group[0].element[3].target[0].comment == "unclear about old addresses"
    assert inst.group[0].element[3].target[0].equivalence == "narrower"
    assert inst.group[0].element[4].code == "billing"
    assert inst.group[0].element[4].target[0].code == "BI"
    assert inst.group[0].element[4].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/address-use"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0190"}
        ).valueUri
    )
    assert inst.id == "cm-address-use-v2"
    assert inst.name == "v2.AddressUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/address-use"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v2-0190"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for AddressUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-use-v2"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_2(base_settings):
    """No. 2 tests collection for ConceptMap.
    Test File: cm-address-use-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-address-use-v2.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_2(inst2)


def impl_conceptmap_3(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WP"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "TMP"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "OLD"
    assert inst.group[0].element[3].target[0].comment == "Bad or Old"
    assert inst.group[0].element[3].target[0].equivalence == "narrower"
    assert inst.group[0].element[3].target[1].code == "BAD"
    assert inst.group[0].element[3].target[1].comment == "Bad or Old"
    assert inst.group[0].element[3].target[1].equivalence == "narrower"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/address-use"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-AddressUse"}
        ).valueUri
    )
    assert inst.id == "cm-address-use-v3"
    assert inst.name == "v3.AddressUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/address-use"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for AddressUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-use-v3"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_3(base_settings):
    """No. 3 tests collection for ConceptMap.
    Test File: cm-address-use-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-address-use-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_3(inst2)


def impl_conceptmap_4(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "male"
    assert inst.group[0].element[0].target[0].code == "M"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "female"
    assert inst.group[0].element[1].target[0].code == "F"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "other"
    assert inst.group[0].element[2].target[0].code == "A"
    assert inst.group[0].element[2].target[0].equivalence == "narrower"
    assert inst.group[0].element[2].target[1].code == "O"
    assert inst.group[0].element[2].target[1].equivalence == "narrower"
    assert inst.group[0].element[3].code == "unknown"
    assert inst.group[0].element[3].target[0].code == "U"
    assert inst.group[0].element[3].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/administrative-gender"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0001"}
        ).valueUri
    )
    assert inst.id == "cm-administrative-gender-v2"
    assert inst.name == "v2.AdministrativeGender"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/administrative-gender"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v2-0001"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for AdministrativeGender"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-administrative-gender-v2"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_4(base_settings):
    """No. 4 tests collection for ConceptMap.
    Test File: cm-administrative-gender-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-administrative-gender-v2.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_4(inst2)


def impl_conceptmap_5(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "male"
    assert inst.group[0].element[0].target[0].code == "M"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "female"
    assert inst.group[0].element[1].target[0].code == "F"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "other"
    assert inst.group[0].element[2].target[0].code == "UN"
    assert inst.group[0].element[2].target[0].equivalence == "wider"
    assert inst.group[0].element[3].code == "unknown"
    assert inst.group[0].element[3].target[0].code == "UNK"
    assert inst.group[0].element[3].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/administrative-gender"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://terminology.hl7.org/CodeSystem/v3-AdministrativeGender"
            }
        ).valueUri
    )
    assert inst.id == "cm-administrative-gender-v3"
    assert inst.name == "v3.AdministrativeGender"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/administrative-gender"
    assert inst.status == "draft"
    assert (
        inst.targetCanonical
        == "http://terminology.hl7.org/ValueSet/v3-AdministrativeGender"
    )
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for AdministrativeGender"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-administrative-gender-v3"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_5(base_settings):
    """No. 5 tests collection for ConceptMap.
    Test File: cm-administrative-gender-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-administrative-gender-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_5(inst2)


def impl_conceptmap_6(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "phone"
    assert inst.group[0].element[0].target[0].code == "PH"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "fax"
    assert inst.group[0].element[1].target[0].code == "FX"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "email"
    assert inst.group[0].element[2].target[0].code == "Internet"
    assert inst.group[0].element[2].target[0].comment == "for email addresses"
    assert inst.group[0].element[2].target[0].equivalence == "wider"
    assert inst.group[0].element[3].code == "pager"
    assert inst.group[0].element[3].target[0].code == "BP"
    assert inst.group[0].element[3].target[0].equivalence == "equivalent"
    assert inst.group[0].element[4].code == "url"
    assert inst.group[0].element[4].target[0].code == "Internet"
    assert (
        inst.group[0].element[4].target[0].comment == "for non-email kinds of addresses"
    )
    assert inst.group[0].element[4].target[0].equivalence == "wider"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/contact-point-system"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0202"}
        ).valueUri
    )
    assert inst.id == "cm-contact-point-system-v2"
    assert inst.name == "v2.ContactPointSystem"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/contact-point-system"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v2-0202"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for ContactPointSystem"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-system-v2"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_6(base_settings):
    """No. 6 tests collection for ConceptMap.
    Test File: cm-contact-point-system-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-system-v2.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_6(inst2)


def impl_conceptmap_7(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "PRN"
    assert inst.group[0].element[0].target[0].equivalence == "narrower"
    assert inst.group[0].element[0].target[1].code == "ORN"
    assert inst.group[0].element[0].target[1].equivalence == "narrower"
    assert inst.group[0].element[0].target[2].code == "VHN"
    assert inst.group[0].element[0].target[2].equivalence == "narrower"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WPN"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "mobile"
    assert inst.group[0].element[2].target[0].code == "PRS"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/contact-point-use"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v2-0201"}
        ).valueUri
    )
    assert inst.id == "cm-contact-point-use-v2"
    assert inst.name == "v2.ContactPointUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/contact-point-use"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v2-0201"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for ContactPointUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-use-v2"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_7(base_settings):
    """No. 7 tests collection for ConceptMap.
    Test File: cm-contact-point-use-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-use-v2.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_7(inst2)


def impl_conceptmap_8(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WP"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "TMP"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "OLD"
    assert inst.group[0].element[3].target[0].comment == "Old and Bad"
    assert inst.group[0].element[3].target[0].equivalence == "narrower"
    assert inst.group[0].element[3].target[1].code == "BAD"
    assert inst.group[0].element[3].target[1].comment == "Old and Bad"
    assert inst.group[0].element[3].target[1].equivalence == "narrower"
    assert inst.group[0].element[4].code == "mobile"
    assert inst.group[0].element[4].target[0].code == "MC"
    assert inst.group[0].element[4].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/contact-point-use"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-AddressUse"}
        ).valueUri
    )
    assert inst.id == "cm-contact-point-use-v3"
    assert inst.name == "v3.ContactPointUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/contact-point-use"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for ContactPointUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-use-v3"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_8(base_settings):
    """No. 8 tests collection for ConceptMap.
    Test File: cm-contact-point-use-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-use-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_8(inst2)


def impl_conceptmap_9(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "unknown"
    assert inst.group[0].element[0].target[0].code == "UNK"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "asked-unknown"
    assert inst.group[0].element[1].target[0].code == "ASKU"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "temp-unknown"
    assert inst.group[0].element[2].target[0].code == "NAV"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert inst.group[0].element[3].code == "not-asked"
    assert inst.group[0].element[3].target[0].code == "NASK"
    assert inst.group[0].element[3].target[0].equivalence == "equivalent"
    assert inst.group[0].element[4].code == "masked"
    assert inst.group[0].element[4].target[0].code == "MSK"
    assert inst.group[0].element[4].target[0].equivalence == "equivalent"
    assert inst.group[0].element[5].code == "not-applicable"
    assert inst.group[0].element[5].target[0].code == "NA"
    assert inst.group[0].element[5].target[0].equivalence == "equivalent"
    assert inst.group[0].element[6].code == "negative-infinity"
    assert inst.group[0].element[6].target[0].code == "NINF"
    assert inst.group[0].element[6].target[0].equivalence == "equivalent"
    assert inst.group[0].element[7].code == "positive-infinity"
    assert inst.group[0].element[7].target[0].code == "PINF"
    assert inst.group[0].element[7].target[0].equivalence == "equivalent"
    assert inst.group[0].element[8].code == "not-permitted"
    assert inst.group[0].element[8].target[0].code == "OTH"
    assert inst.group[0].element[8].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/data-absent-reason"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-NullFlavor"}
        ).valueUri
    )
    assert inst.id == "cm-data-absent-reason-v3"
    assert inst.name == "v3.DataAbsentReason"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/data-absent-reason"
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v3-NullFlavor"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for DataAbsentReason"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-data-absent-reason-v3"}
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_9(base_settings):
    """No. 9 tests collection for ConceptMap.
    Test File: cm-data-absent-reason-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-data-absent-reason-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_9(inst2)


def impl_conceptmap_10(inst):
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2022-05-28T12:47:40+10:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "current"
    assert inst.group[0].element[0].target[0].code == "active"
    assert inst.group[0].element[0].target[0].equivalence == "equivalent"
    assert inst.group[0].element[1].code == "superseded"
    assert inst.group[0].element[1].target[0].code == "obsolete"
    assert inst.group[0].element[1].target[0].equivalence == "equivalent"
    assert inst.group[0].element[2].code == "entered-in-error"
    assert inst.group[0].element[2].target[0].code == "nullified"
    assert inst.group[0].element[2].target[0].equivalence == "equivalent"
    assert (
        inst.group[0].source
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/document-reference-status"}
        ).valueUri
    )
    assert (
        inst.group[0].target
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActStatus"}
        ).valueUri
    )
    assert inst.id == "cm-document-reference-status-v3"
    assert inst.name == "v3.DocumentReferenceStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert (
        inst.sourceCanonical == "http://hl7.org/fhir/ValueSet/document-reference-status"
    )
    assert inst.status == "draft"
    assert inst.targetCanonical == "http://terminology.hl7.org/ValueSet/v3-ActStatus"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for DocumentReferenceStatus"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://hl7.org/fhir/ConceptMap/cm-document-reference-status-v3"
            }
        ).valueUri
    )
    assert inst.version == "4.3.0"


def test_conceptmap_10(base_settings):
    """No. 10 tests collection for ConceptMap.
    Test File: cm-document-reference-status-v3.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "cm-document-reference-status-v3.json"
    )
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_10(inst2)
