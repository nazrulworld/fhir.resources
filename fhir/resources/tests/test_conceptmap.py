# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/ConceptMap
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "postal"
    assert inst.group[0].element[0].target[0].code == "PST"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "physical"
    assert inst.group[0].element[1].target[0].code == "PHYS"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/address-type"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v3-AddressUse"
    assert inst.id == "cm-address-type-v3"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v3.AddressType"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/address-type"
    assert inst.status == "draft"
    assert (
        inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    )
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for AddressType"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-type-v3"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "O"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "C"
    assert inst.group[0].element[2].target[0].relationship == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "BA"
    assert inst.group[0].element[3].target[0].comment == "unclear about old addresses"
    assert (
        inst.group[0].element[3].target[0].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[4].code == "billing"
    assert inst.group[0].element[4].target[0].code == "BI"
    assert inst.group[0].element[4].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/address-use"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v2-0190"
    assert inst.id == "cm-address-use-v2"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v2.AddressUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/address-use"
    assert inst.status == "draft"
    assert inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v2-0190"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for AddressUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-use-v2"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WP"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "TMP"
    assert inst.group[0].element[2].target[0].relationship == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "OLD"
    assert inst.group[0].element[3].target[0].comment == "Bad or Old"
    assert (
        inst.group[0].element[3].target[0].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[3].target[1].code == "BAD"
    assert inst.group[0].element[3].target[1].comment == "Bad or Old"
    assert (
        inst.group[0].element[3].target[1].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].source == "http://hl7.org/fhir/address-use"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v3-AddressUse"
    assert inst.id == "cm-address-use-v3"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v3.AddressUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/address-use"
    assert inst.status == "draft"
    assert (
        inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    )
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for AddressUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-address-use-v3"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "male"
    assert inst.group[0].element[0].target[0].code == "M"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "female"
    assert inst.group[0].element[1].target[0].code == "F"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "other"
    assert inst.group[0].element[2].target[0].code == "A"
    assert inst.group[0].element[2].target[0].comment == (
        "Source concept 'other' is broader than target concept "
        "'Ambiguous' because target concept does not include 'Other'"
    )
    assert (
        inst.group[0].element[2].target[0].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[2].target[1].code == "O"
    assert inst.group[0].element[2].target[1].comment == (
        "Source concept 'other' is broader than target concept "
        "'Other' because target concept does not include 'Ambiguous'"
    )
    assert (
        inst.group[0].element[2].target[1].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[3].code == "unknown"
    assert inst.group[0].element[3].target[0].code == "U"
    assert inst.group[0].element[3].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/administrative-gender"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v2-0001"
    assert inst.id == "cm-administrative-gender-v2"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v2.AdministrativeGender"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert (
        inst.sourceScopeCanonical
        == "http://hl7.org/fhir/ValueSet/administrative-gender"
    )
    assert inst.status == "draft"
    assert inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v2-0001"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for AdministrativeGender"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-administrative-gender-v2"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "male"
    assert inst.group[0].element[0].target[0].code == "M"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "female"
    assert inst.group[0].element[1].target[0].code == "F"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "other"
    assert inst.group[0].element[2].target[0].code == "UN"
    assert (
        inst.group[0].element[2].target[0].relationship
        == "source-is-narrower-than-target"
    )
    assert inst.group[0].element[3].code == "unknown"
    assert inst.group[0].element[3].target[0].code == "UNK"
    assert inst.group[0].element[3].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/administrative-gender"
    assert inst.group[0].target == (
        "http://terminology.hl7.org/CodeSystem/v3-" "AdministrativeGender"
    )
    assert inst.id == "cm-administrative-gender-v3"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v3.AdministrativeGender"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert (
        inst.sourceScopeCanonical
        == "http://hl7.org/fhir/ValueSet/administrative-gender"
    )
    assert inst.status == "draft"
    assert (
        inst.targetScopeCanonical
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
    assert inst.version == "5.0.0"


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
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2020-12-24T21:13:15+00:00"}
        ).valueDateTime
    )
    assert inst.description == "v3 map for CompositionStatus"
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "preliminary"
    assert inst.group[0].element[0].target[0].code == "active"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "final"
    assert inst.group[0].element[1].target[0].code == "completed"
    assert (
        inst.group[0].element[1].target[0].relationship
        == "source-is-narrower-than-target"
    )
    assert inst.group[0].element[2].code == "amended"
    assert inst.group[0].element[2].target[0].code == "completed"
    assert (
        inst.group[0].element[2].target[0].relationship
        == "source-is-narrower-than-target"
    )
    assert inst.group[0].element[3].code == "entered-in-error"
    assert inst.group[0].element[3].target[0].code == "nullified"
    assert inst.group[0].element[3].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/composition-status"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v3-ActStatus"
    assert inst.id == "cm-composition-status-v3"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.14.9"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareableconceptmap"
    )
    assert inst.name == "V3CompositionStatus"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for CompositionStatus"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-composition-status-v3"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_conceptmap_6(base_settings):
    """No. 6 tests collection for ConceptMap.
    Test File: cm-composition-status-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-composition-status-v3.json"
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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "phone"
    assert inst.group[0].element[0].target[0].code == "PH"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "fax"
    assert inst.group[0].element[1].target[0].code == "FX"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "email"
    assert inst.group[0].element[2].target[0].code == "Internet"
    assert inst.group[0].element[2].target[0].comment == "for email addresses"
    assert (
        inst.group[0].element[2].target[0].relationship
        == "source-is-narrower-than-target"
    )
    assert inst.group[0].element[3].code == "pager"
    assert inst.group[0].element[3].target[0].code == "BP"
    assert inst.group[0].element[3].target[0].relationship == "equivalent"
    assert inst.group[0].element[4].code == "url"
    assert inst.group[0].element[4].target[0].code == "Internet"
    assert (
        inst.group[0].element[4].target[0].comment == "for non-email kinds of addresses"
    )
    assert (
        inst.group[0].element[4].target[0].relationship
        == "source-is-narrower-than-target"
    )
    assert inst.group[0].source == "http://hl7.org/fhir/contact-point-system"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v2-0202"
    assert inst.id == "cm-contact-point-system-v2"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v2.ContactPointSystem"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert (
        inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/contact-point-system"
    )
    assert inst.status == "draft"
    assert inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v2-0202"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for ContactPointSystem"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-system-v2"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_conceptmap_7(base_settings):
    """No. 7 tests collection for ConceptMap.
    Test File: cm-contact-point-system-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-system-v2.json"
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
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "PRN"
    assert (
        inst.group[0].element[0].target[0].comment
        == "FHIR doesn't distinguish types of homes for contacts"
    )
    assert (
        inst.group[0].element[0].target[0].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[0].target[1].code == "ORN"
    assert (
        inst.group[0].element[0].target[1].comment
        == "FHIR doesn't distinguish types of homes for contacts"
    )
    assert (
        inst.group[0].element[0].target[1].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[0].target[2].code == "VHN"
    assert (
        inst.group[0].element[0].target[2].comment
        == "FHIR doesn't distinguish types of homes for contacts"
    )
    assert (
        inst.group[0].element[0].target[2].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WPN"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "mobile"
    assert inst.group[0].element[2].target[0].code == "PRS"
    assert inst.group[0].element[2].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/contact-point-use"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v2-0201"
    assert inst.id == "cm-contact-point-use-v2"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v2.ContactPointUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/contact-point-use"
    assert inst.status == "draft"
    assert inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v2-0201"
    assert inst.text.status == "extensions"
    assert inst.title == "v2 map for ContactPointUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-use-v2"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_conceptmap_8(base_settings):
    """No. 8 tests collection for ConceptMap.
    Test File: cm-contact-point-use-v2.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-use-v2.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_8(inst2)


def impl_conceptmap_9(inst):
    assert inst.contact[0].telecom[0].system == "url"
    assert inst.contact[0].telecom[0].value == "http://hl7.org/fhir"
    assert inst.contact[0].telecom[1].system == "email"
    assert inst.contact[0].telecom[1].value == "fhir@lists.hl7.org"
    assert (
        inst.date
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2023-03-26T15:21:02+11:00"}
        ).valueDateTime
    )
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "home"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "work"
    assert inst.group[0].element[1].target[0].code == "WP"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "temp"
    assert inst.group[0].element[2].target[0].code == "TMP"
    assert inst.group[0].element[2].target[0].relationship == "equivalent"
    assert inst.group[0].element[3].code == "old"
    assert inst.group[0].element[3].target[0].code == "OLD"
    assert inst.group[0].element[3].target[0].comment == "Old and Bad"
    assert (
        inst.group[0].element[3].target[0].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[3].target[1].code == "BAD"
    assert inst.group[0].element[3].target[1].comment == "Old and Bad"
    assert (
        inst.group[0].element[3].target[1].relationship
        == "source-is-broader-than-target"
    )
    assert inst.group[0].element[4].code == "mobile"
    assert inst.group[0].element[4].target[0].code == "MC"
    assert inst.group[0].element[4].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/contact-point-use"
    assert inst.group[0].target == "http://terminology.hl7.org/CodeSystem/v3-AddressUse"
    assert inst.id == "cm-contact-point-use-v3"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert inst.name == "v3.ContactPointUse"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.sourceScopeCanonical == "http://hl7.org/fhir/ValueSet/contact-point-use"
    assert inst.status == "draft"
    assert (
        inst.targetScopeCanonical == "http://terminology.hl7.org/ValueSet/v3-AddressUse"
    )
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for ContactPointUse"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-contact-point-use-v3"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_conceptmap_9(base_settings):
    """No. 9 tests collection for ConceptMap.
    Test File: cm-contact-point-use-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-contact-point-use-v3.json"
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
            {"valueDateTime": "2020-12-24T21:13:15+00:00"}
        ).valueDateTime
    )
    assert inst.description == "v3 map for DetectedIssueSeverity"
    assert inst.experimental is False
    assert inst.group[0].element[0].code == "high"
    assert inst.group[0].element[0].target[0].code == "H"
    assert inst.group[0].element[0].target[0].relationship == "equivalent"
    assert inst.group[0].element[1].code == "moderate"
    assert inst.group[0].element[1].target[0].code == "M"
    assert inst.group[0].element[1].target[0].relationship == "equivalent"
    assert inst.group[0].element[2].code == "low"
    assert inst.group[0].element[2].target[0].code == "L"
    assert inst.group[0].element[2].target[0].relationship == "equivalent"
    assert inst.group[0].source == "http://hl7.org/fhir/detectedissue-severity"
    assert (
        inst.group[0].target
        == "http://terminology.hl7.org/CodeSystem/v3-ObservationValue"
    )
    assert inst.id == "cm-detectedissue-severity-v3"
    assert (
        inst.identifier[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:ietf:rfc:3986"}
        ).valueUri
    )
    assert inst.identifier[0].value == "urn:oid:2.16.840.1.113883.4.642.14.10"
    assert inst.jurisdiction[0].coding[0].code == "001"
    assert inst.jurisdiction[0].coding[0].display == "World"
    assert (
        inst.jurisdiction[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://unstats.un.org/unsd/methods/m49/m49.htm"}
        ).valueUri
    )
    assert (
        inst.meta.profile[0]
        == "http://hl7.org/fhir/StructureDefinition/shareableconceptmap"
    )
    assert inst.name == "V3DetectedIssueSeverity"
    assert inst.publisher == "HL7 (FHIR Project)"
    assert inst.status == "draft"
    assert inst.text.status == "extensions"
    assert inst.title == "v3 map for DetectedIssueSeverity"
    assert (
        inst.url
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://hl7.org/fhir/ConceptMap/cm-detectedissue-severity-v3"}
        ).valueUri
    )
    assert inst.version == "5.0.0"


def test_conceptmap_10(base_settings):
    """No. 10 tests collection for ConceptMap.
    Test File: cm-detectedissue-severity-v3.json
    """
    filename = base_settings["unittest_data_dir"] / "cm-detectedissue-severity-v3.json"
    inst = conceptmap.ConceptMap.model_validate_json(filename.read_bytes())
    assert "ConceptMap" == inst.get_resource_type()

    impl_conceptmap_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "ConceptMap" == data["resourceType"]

    inst2 = conceptmap.ConceptMap(**data)
    impl_conceptmap_10(inst2)
