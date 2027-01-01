from __future__ import annotations as _annotations

import functools
import typing

from fhir_core import fhirabstractmodel
from pydantic import Field, model_validator
from pydantic_core import PydanticCustomError

from . import fhirtypes

__author__ = "Md Nazrul Islam"
__email__ = "email2nazrul@gmail.com"


class FHIRPrimitiveExtension(fhirabstractmodel.FHIRAbstractModel):
    """@see: https://www.hl7.org/fhir/extensibility.html
    Extensibility feature for FHIR Primitive Data Types."""

    __resource_type__ = "FHIRPrimitiveExtension"

    id: typing.Optional[fhirtypes.StringType] = Field(
        default=None,
        alias="id",
        title="Type `String`",
        description="Unique id for inter-element referencing",
        # if property is an element of this resource.
        json_schema_extra={"element_property": False},
    )

    extension: typing.Optional[typing.List[fhirtypes.ExtensionType]] = Field(
        None,
        alias="extension",
        title="List of `Extension` items (represented as `dict` in JSON)",
        description="Additional content defined by implementations",
        # if property is an element of this resource.
        json_schema_extra={"element_property": False},
    )

    @model_validator(mode="before")
    def validate_extension_or_fhir_comment_required(
        cls, values: typing.Any
    ) -> typing.Any:
        """Conditional Required Validation"""
        # A "before" validator gets the raw input, which may be no dict at all.
        get = getattr(values, "get", None)
        if get is None:
            get = functools.partial(getattr, values)
        extension = get("extension", None)
        fhir_comments = get("fhir_comments", None)

        if get("id", None) is None and extension is None and fhir_comments is None:
            raise PydanticCustomError(
                "model_validation_format",
                "One of field value is required.",
                {},
            )
        return values

    @classmethod
    def elements_sequence(cls) -> typing.List[str]:
        """returning all element names from ``FHIRPrimitiveExtension`` according to specification,
        with preserving original sequence order.
        """
        return ["id", "extension"]
