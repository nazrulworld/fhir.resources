"""Regression tests for #226: FHIRPrimitiveExtension validation on non-dict inputs."""

import importlib
import types

import pytest
from pydantic import ValidationError

PACKAGES = ("fhir.resources", "fhir.resources.R4B", "fhir.resources.STU3")


def _get_primitive_extension_cls(package: str):
    return importlib.import_module(
        package + ".fhirprimitiveextension"
    ).FHIRPrimitiveExtension


@pytest.mark.parametrize("package", PACKAGES)
@pytest.mark.parametrize("invalid_input", ["x", None, [], {}])
def test_model_validate_invalid_inputs_raise_validation_error(package, invalid_input):
    cls = _get_primitive_extension_cls(package)

    with pytest.raises(ValidationError) as exc_info:
        cls.model_validate(invalid_input)

    assert exc_info.value.errors()[0]["type"] == "model_validation_format"


@pytest.mark.parametrize("package", PACKAGES)
@pytest.mark.parametrize("invalid_json", ['"x"', "null", "[]"])
def test_model_validate_json_invalid_inputs_raise_validation_error(
    package, invalid_json
):
    cls = _get_primitive_extension_cls(package)

    with pytest.raises(ValidationError) as exc_info:
        cls.model_validate_json(invalid_json)

    assert exc_info.value.errors()[0]["type"] == "model_validation_format"


@pytest.mark.parametrize("package", PACKAGES)
def test_from_attributes_validation(package):
    cls = _get_primitive_extension_cls(package)

    empty_obj = types.SimpleNamespace(id=None, extension=None, fhir_comments=None)
    with pytest.raises(ValidationError) as exc_info:
        cls.model_validate(empty_obj, from_attributes=True)
    assert exc_info.value.errors()[0]["type"] == "model_validation_format"

    valid_obj = types.SimpleNamespace(id="a", extension=None, fhir_comments=None)
    model = cls.model_validate(valid_obj, from_attributes=True)
    assert model.id == "a"


@pytest.mark.parametrize("package", PACKAGES)
def test_dict_with_id_validates(package):
    cls = _get_primitive_extension_cls(package)

    model = cls.model_validate({"id": "a"})
    assert model.id == "a"
