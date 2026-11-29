# -*- coding: utf-8 -*-
"""
Profile: http://hl7.org/fhir/StructureDefinition/Procedure
Release: R5
Version: 5.0.0
Build ID: 2aecd53
Last updated: 2023-03-26T15:21:02.749+11:00
"""
from .. import procedure
from .conftest import ExternalValidatorModel


def impl_procedure_1(inst):
    assert (
        inst.basedOn[0].display
        == "Peter's Long Term Service and Supports (LTSS) Care Plan"
    )
    assert inst.code.coding[0].code == "T1019"
    assert inst.code.coding[0].display == (
        "Personal care services, per 15 minutes, not for an inpatient"
        " or resident of a hospital, nursing facility, icf/mr or imd,"
        " part of the individualized plan of treatment."
    )
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "https://www.cms.gov/Medicare/Coding/HCPCSReleaseCodeSets/Alpha-Numeric-HCPCS.html"
            }
        ).valueUri
    )
    assert inst.code.text == "Personal care services"
    assert inst.id == "HCBS"
    assert inst.location.display == "Peter's Home"
    assert inst.location.reference == "Location/ph"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == (
        "Assisted with bathing and dressing, doing laundry, and meal " "preparation"
    )
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2018-04-05"}
        ).valueDateTime
    )
    assert inst.performer[0].actor.display == "Adam Careful"
    assert inst.performer[0].actor.reference == "Practitioner/example"
    assert inst.status == "completed"
    assert inst.subject.display == "Peter James"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.status == "generated"


def test_procedure_1(base_settings):
    """No. 1 tests collection for Procedure.
    Test File: procedure-example-HCBS.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-HCBS.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_1(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_1(inst2)


def impl_procedure_2(inst):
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
    assert inst.identifier[0].value == "12345"
    assert (
        inst.instantiatesUri[0]
        == ExternalValidatorModel.model_validate(
            {
                "valueUri": "http://example.org/protocol-for-hypertension-during-pregnancy"
            }
        ).valueUri
    )
    assert (
        inst.location.display
        == "Burgers University Medical Center, South Wing, second floor"
    )
    assert inst.location.reference == "Location/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.display == "Maternity CareTeam"
    assert inst.performer[0].actor.reference == "CareTeam/example"
    assert inst.performer[0].onBehalfOf.display == "University Medical Hospital"
    assert inst.performer[0].onBehalfOf.reference == "Organization/f001"
    assert inst.reason[0].reference.display == "Blood Pressure"
    assert inst.reason[0].reference.reference == "Observation/blood-pressure"
    assert inst.status == "not-done"
    assert inst.statusReason.coding[0].code == "398254007"
    assert inst.statusReason.coding[0].display == "  Pre-eclampsia (disorder)"
    assert (
        inst.statusReason.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.statusReason.text == "Pre-eclampsia"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Ambulation '
        "procedure was not done</div>"
    )
    assert inst.text.status == "generated"


def test_procedure_2(base_settings):
    """No. 2 tests collection for Procedure.
    Test File: procedure-example-ambulation.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-ambulation.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_2(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_2(inst2)


def impl_procedure_3(inst):
    assert inst.id == "appendectomy-narrative"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Routine '
        "Appendectomy in April 2013 performed by Dr Cecil "
        "Surgeon</div>"
    )
    assert inst.text.status == "additional"


def test_procedure_3(base_settings):
    """No. 3 tests collection for Procedure.
    Test File: procedure-example-appendectomy-narrative.json
    """
    filename = (
        base_settings["unittest_data_dir"]
        / "procedure-example-appendectomy-narrative.json"
    )
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_3(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_3(inst2)


def impl_procedure_4(inst):
    assert inst.bodySite[0].coding[0].code == "368225008"
    assert inst.bodySite[0].coding[0].display == "Entire Left Forearm"
    assert (
        inst.bodySite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.bodySite[0].text == "Left forearm"
    assert inst.category[0].coding[0].code == "103693007"
    assert inst.category[0].coding[0].display == "Diagnostic procedure (procedure)"
    assert (
        inst.category[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.category[0].text == "Diagnostic procedure"
    assert inst.code.coding[0].code == "90105005"
    assert inst.code.coding[0].display == "Biopsy of soft tissue of forearm (Procedure)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Biopsy of suspected melanoma L) arm"
    assert inst.complication[0].concept.coding[0].code == "67750007"
    assert (
        inst.complication[0].concept.coding[0].display
        == "Ineffective airway clearance (finding)"
    )
    assert (
        inst.complication[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.complication[0].concept.text == "Ineffective airway clearance"
    assert inst.followUp[0].text == "Review in clinic"
    assert inst.id == "biopsy"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.note[0].text == "Standard Biopsy"
    assert (
        inst.occurrenceDateTime
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-02-03"}
        ).valueDateTime
    )
    assert inst.performer[0].actor.display == "Dr Bert Biopser"
    assert inst.performer[0].actor.reference == "Practitioner/example"
    assert (
        inst.reason[0].concept.text
        == "Dark lesion l) forearm. getting darker last 3 months."
    )
    assert (
        inst.recorded
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2014-02-03"}
        ).valueDateTime
    )
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Biopsy of '
        "suspected melanoma L) arm</div>"
    )
    assert inst.text.status == "generated"
    assert inst.used[0].concept.coding[0].code == "79068005"
    assert inst.used[0].concept.coding[0].display == "Needle, device (physical object)"
    assert (
        inst.used[0].concept.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.used[0].concept.text == "30-guage needle"


def test_procedure_4(base_settings):
    """No. 4 tests collection for Procedure.
    Test File: procedure-example-biopsy.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-biopsy.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_4(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_4(inst2)


def impl_procedure_5(inst):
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
    assert (
        inst.location.display
        == "Burgers University Medical Center, South Wing, second floor"
    )
    assert inst.location.reference == "Location/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.partOf[0].display == "Colonoscopy"
    assert inst.partOf[0].reference == "Procedure/colonoscopy"
    assert inst.performer[0].actor.display == "Dr Adam Careful"
    assert inst.performer[0].actor.reference == "Practitioner/example"
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Biopsy of colon,'
        " which was part of colonoscopy</div>"
    )
    assert inst.text.status == "generated"


def test_procedure_5(base_settings):
    """No. 5 tests collection for Procedure.
    Test File: procedure-example-colon-biopsy.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "procedure-example-colon-biopsy.json"
    )
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_5(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_5(inst2)


def impl_procedure_6(inst):
    assert inst.code.coding[0].code == "73761001"
    assert inst.code.coding[0].display == "Colonoscopy (procedure)"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.text == "Colonoscopy"
    assert inst.complication[0].reference.display == "Perforated intestine condition"
    assert inst.id == "colonoscopy"
    assert inst.identifier[0].value == "12345"
    assert (
        inst.location.display
        == "Burgers University Medical Center, South Wing, second floor"
    )
    assert inst.location.reference == "Location/1"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert inst.performer[0].actor.display == "Dr Adam Careful"
    assert inst.performer[0].actor.reference == "Practitioner/example"
    assert inst.status == "completed"
    assert inst.subject.reference == "Patient/example"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Colonoscopy with'
        " complication</div>"
    )
    assert inst.text.status == "generated"
    assert inst.used[0].reference.display == "Colonoscope device"


def test_procedure_6(base_settings):
    """No. 6 tests collection for Procedure.
    Test File: procedure-example-colonoscopy.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-colonoscopy.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_6(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_6(inst2)


def impl_procedure_7(inst):
    assert inst.basedOn[0].display == "Order for health education"
    assert inst.basedOn[0].reference == "ServiceRequest/education"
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
    assert inst.location.display == "Southside Community Health Center"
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
    assert inst.performer[0].actor.display == "Pamela Educator, RN"
    assert inst.reason[0].concept.text == "early detection of breast mass"
    assert inst.status == "completed"
    assert inst.subject.display == "Jane Doe"
    assert inst.text.div == (
        '<div xmlns="http://www.w3.org/1999/xhtml">Health education'
        " - breast examination for early detection of breast "
        "mass</div>"
    )
    assert inst.text.status == "generated"


def test_procedure_7(base_settings):
    """No. 7 tests collection for Procedure.
    Test File: procedure-example-education.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-education.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_7(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_7(inst2)


def impl_procedure_8(inst):
    assert inst.bodySite[0].coding[0].code == "17401000"
    assert inst.bodySite[0].coding[0].display == "Heart valve structure"
    assert (
        inst.bodySite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "34068001"
    assert inst.code.coding[0].display == "Heart valve replacement"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/f001"
    assert inst.followUp[0].text == "described in care plan"
    assert inst.id == "f001"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrencePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2011-06-27"}
        ).valueDateTime
    )
    assert (
        inst.occurrencePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2011-06-26"}
        ).valueDateTime
    )
    assert inst.outcome.text == "improved blood circulation"
    assert inst.performer[0].actor.display == "P. Voigt"
    assert inst.performer[0].actor.reference == "Practitioner/f002"
    assert inst.performer[0].function.coding[0].code == "01.000"
    assert inst.performer[0].function.coding[0].display == "Arts"
    assert (
        inst.performer[0].function.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.15.111"}
        ).valueUri
    )
    assert inst.performer[0].function.text == "Care role"
    assert inst.reason[0].concept.text == "Heart valve disorder"
    assert inst.report[0].display == "Lab results blood test"
    assert inst.report[0].reference == "DiagnosticReport/f001"
    assert inst.status == "completed"
    assert inst.subject.display == "P. van de Heuvel"
    assert inst.subject.reference == "Patient/f001"
    assert inst.text.status == "generated"


def test_procedure_8(base_settings):
    """No. 8 tests collection for Procedure.
    Test File: procedure-example-f001-heart.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-f001-heart.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_8(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_8(inst2)


def impl_procedure_9(inst):
    assert inst.bodySite[0].coding[0].code == "39607008"
    assert inst.bodySite[0].coding[0].display == "Lung structure"
    assert (
        inst.bodySite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "359615001"
    assert inst.code.coding[0].display == "Partial lobectomy of lung"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/f002"
    assert inst.followUp[0].text == "described in care plan"
    assert inst.id == "f002"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrencePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-08T09:30:10+01:00"}
        ).valueDateTime
    )
    assert (
        inst.occurrencePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-08T09:00:10+01:00"}
        ).valueDateTime
    )
    assert inst.outcome.text == "improved blood circulation"
    assert inst.performer[0].actor.display == "M.I.M. Versteegh"
    assert inst.performer[0].actor.reference == "Practitioner/f003"
    assert inst.performer[0].function.coding[0].code == "01.000"
    assert inst.performer[0].function.coding[0].display == "Arts"
    assert (
        inst.performer[0].function.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.15.111"}
        ).valueUri
    )
    assert inst.performer[0].function.text == "Care role"
    assert (
        inst.performer[0].period.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-08T09:30:10+01:00"}
        ).valueDateTime
    )
    assert (
        inst.performer[0].period.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-08T09:00:10+01:00"}
        ).valueDateTime
    )
    assert inst.reason[0].concept.text == "Malignant tumor of lung"
    assert inst.report[0].display == "Lab results blood test"
    assert inst.report[0].reference == "DiagnosticReport/f001"
    assert inst.status == "completed"
    assert inst.subject.display == "P. van de Heuvel"
    assert inst.subject.reference == "Patient/f001"
    assert inst.text.status == "generated"


def test_procedure_9(base_settings):
    """No. 9 tests collection for Procedure.
    Test File: procedure-example-f002-lung.json
    """
    filename = base_settings["unittest_data_dir"] / "procedure-example-f002-lung.json"
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_9(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_9(inst2)


def impl_procedure_10(inst):
    assert inst.bodySite[0].coding[0].code == "83030008"
    assert inst.bodySite[0].coding[0].display == "Retropharyngeal area"
    assert (
        inst.bodySite[0].coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.code.coding[0].code == "172960003"
    assert inst.code.coding[0].display == "Incision of retropharyngeal abscess"
    assert (
        inst.code.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://snomed.info/sct"}
        ).valueUri
    )
    assert inst.encounter.reference == "Encounter/f003"
    assert inst.followUp[0].text == "described in care plan"
    assert inst.id == "f003"
    assert inst.meta.tag[0].code == "HTEST"
    assert inst.meta.tag[0].display == "test health data"
    assert (
        inst.meta.tag[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "http://terminology.hl7.org/CodeSystem/v3-ActReason"}
        ).valueUri
    )
    assert (
        inst.occurrencePeriod.end
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-24T10:30:10+01:00"}
        ).valueDateTime
    )
    assert (
        inst.occurrencePeriod.start
        == ExternalValidatorModel.model_validate(
            {"valueDateTime": "2013-03-24T09:30:10+01:00"}
        ).valueDateTime
    )
    assert inst.outcome.text == "removal of the retropharyngeal abscess"
    assert inst.performer[0].actor.display == "E.M.J.M. van den broek"
    assert inst.performer[0].actor.reference == "Practitioner/f001"
    assert inst.performer[0].function.coding[0].code == "01.000"
    assert inst.performer[0].function.coding[0].display == "Arts"
    assert (
        inst.performer[0].function.coding[0].system
        == ExternalValidatorModel.model_validate(
            {"valueUri": "urn:oid:2.16.840.1.113883.2.4.15.111"}
        ).valueUri
    )
    assert inst.performer[0].function.text == "Care role"
    assert inst.reason[0].concept.text == "abcess in retropharyngeal area"
    assert inst.report[0].display == "Lab results blood test"
    assert inst.report[0].reference == "DiagnosticReport/f001"
    assert inst.status == "completed"
    assert inst.subject.display == "P. van de Heuvel"
    assert inst.subject.reference == "Patient/f001"
    assert inst.text.status == "generated"


def test_procedure_10(base_settings):
    """No. 10 tests collection for Procedure.
    Test File: procedure-example-f003-abscess.json
    """
    filename = (
        base_settings["unittest_data_dir"] / "procedure-example-f003-abscess.json"
    )
    inst = procedure.Procedure.model_validate_json(filename.read_bytes())
    assert "Procedure" == inst.get_resource_type()

    impl_procedure_10(inst)

    # testing reverse by generating data from itself and create again.
    data = inst.model_dump()
    assert "Procedure" == data["resourceType"]

    inst2 = procedure.Procedure(**data)
    impl_procedure_10(inst2)
