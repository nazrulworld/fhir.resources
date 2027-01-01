# -*- coding: utf-8 -*-
"""Test-only: do not require ``Questionnaire.item.linkId``.

FHIR STU3 defines ``linkId`` as mandatory (1..1), and the installed package
correctly enforces that. However, many official HL7 example files used by
the test suite contain items with neither ``linkId`` nor ``_linkId``, for
example ``questionnaire-account-questionnaire(qs1).json``. Those files are
invalid, but they must load for the generated tests to pass.

This is not the FHIR "Special Case: Missing data" rule, which still requires
the element to be present with an extension explaining the missing value.

Do not apply this patch in production code.
"""
import typing

__author__ = "Md Nazrul Islam<>"
__email__ = "email2nazrul@gmail.com"

_APPLIED: bool = False


def QuestionnaireItem_get_required_fields(self) -> typing.List[typing.Tuple[str, str]]:
    """https://www.hl7.org/fhir/extensibility.html#Special-Case
    In some cases, implementers might find that they do not have appropriate data for
    an element with minimum cardinality = 1. In this case, the element must be present,
    but unless the resource or a profile on it has made the actual value of the primitive
    data type mandatory, it is possible to provide an extension that explains why
    the primitive value is not present.
    """
    required_fields = [
        # off ("linkId", "linkId__ext"),
        ("type", "type__ext")
    ]
    return required_fields


def SearchParameter_get_required_fields(self) -> typing.List[typing.Tuple[str, str]]:
    """https://www.hl7.org/fhir/extensibility.html#Special-Case
    In some cases, implementers might find that they do not have appropriate data for
    an element with minimum cardinality = 1. In this case, the element must be present,
    but unless the resource or a profile on it has made the actual value of the primitive
    data type mandatory, it is possible to provide an extension that explains why
    the primitive value is not present.
    """
    required_fields = [
        # off ("base", "base__ext"),
        ("code", "code__ext"),
        ("description", "description__ext"),
        ("name", "name__ext"),
        ("status", "status__ext"),
        ("type", "type__ext"),
        ("url", "url__ext"),
    ]
    return required_fields


def apply():
    global _APPLIED
    if _APPLIED is True:
        # Already applied, one time only.
        return

    from fhir.resources.STU3.searchparameter import SearchParameter

    SearchParameter.get_required_fields = SearchParameter_get_required_fields

    from fhir.resources.STU3.questionnaire import QuestionnaireItem

    QuestionnaireItem.get_required_fields = QuestionnaireItem_get_required_fields
    _APPLIED = True
