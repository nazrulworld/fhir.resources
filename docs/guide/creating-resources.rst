Creating resources
==================

Every FHIR resource and complex data type is a Pydantic model. You can create
instances in four ways; pick the one that matches where your data comes from.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Method
     - Use when
   * - ``Model(**kwargs)``
     - You build the resource in Python code.
   * - ``Model.model_validate(dict)``
     - You already have a parsed JSON ``dict``.
   * - ``Model.model_validate_json(str | bytes)``
     - You have raw JSON (HTTP body, file contents). Fastest option.
   * - ``Model.model_validate_xml(...)`` / ``model_validate_yaml(...)``
     - See :doc:`serialization`.

Keyword arguments
-----------------

Pass nested elements either as model instances or as plain ``dict``\ s. Both
are validated the same way.

.. doctest::

   >>> from fhir.resources.patient import Patient
   >>> from fhir.resources.address import Address
   >>> patient = Patient(
   ...     id="p001",
   ...     active=True,
   ...     address=[Address(country="Switzerland"), {"city": "Bern"}],
   ... )
   >>> [type(a).__name__ for a in patient.address]
   ['Address', 'Address']

Field names use the JSON element name (``birthDate``, ``managingOrganization``)
so you can copy names straight from the FHIR specification. The only exceptions
are elements that clash with Python keywords; see :doc:`../reference/naming`.

From a dict or JSON
-------------------

``resourceType`` is optional, but if it is present it must match the model:

.. doctest::

   >>> from fhir.resources.patient import Patient
   >>> Patient.model_validate({"resourceType": "Patient", "id": "p1"}).id
   'p1'
   >>> Patient.model_validate({"resourceType": "Observation"})
   Traceback (most recent call last):
   ...
   pydantic_core._pydantic_core.ValidationError: 1 validation error for Patient
   ...

.. doctest::

   >>> json_str = '''{
   ...     "resourceType": "Patient",
   ...     "id": "p001",
   ...     "active": true,
   ...     "name": [{"text": "Adam Smith"}],
   ...     "birthDate": "1985-06-12"
   ... }'''
   >>> pat = Patient.model_validate_json(json_str)
   >>> pat.name[0].text
   'Adam Smith'

Looking up a model by name
--------------------------

:func:`fhir.resources.get_fhir_model_class` returns the R5 class for a resource
or data type name. It is handy for generic code that receives
``resourceType`` at runtime:

.. doctest::

   >>> import json
   >>> from fhir.resources import get_fhir_model_class
   >>> payload = json.loads('{"resourceType": "Practitioner", "id": "dr-1"}')
   >>> model = get_fhir_model_class(payload["resourceType"])
   >>> model.model_validate(payload).id
   'dr-1'
   >>> get_fhir_model_class("NotAResource")
   Traceback (most recent call last):
   ...
   ValueError: NotAResource is not a valid FHIR Model

.. note::

   ``get_fhir_model_class`` replaces the ``construct_fhir_element`` and
   ``FHIRElementFactory`` helpers of older versions. See :doc:`../migration`.

Bundles and contained resources
-------------------------------

Fields typed as ``Resource`` (``Bundle.entry.resource``,
``DomainResource.contained``, ``Parameters.parameter.resource`` …) are
polymorphic: the right class is chosen from each item's ``resourceType``.

.. doctest::

   >>> from fhir.resources.bundle import Bundle
   >>> bundle = Bundle.model_validate({
   ...     "resourceType": "Bundle",
   ...     "type": "collection",
   ...     "entry": [
   ...         {"resource": {"resourceType": "Patient", "id": "a"}},
   ...         {"resource": {"resourceType": "Observation", "status": "final",
   ...                       "code": {"text": "Heart rate"}}},
   ...     ],
   ... })
   >>> [type(e.resource).__name__ for e in bundle.entry]
   ['Patient', 'Observation']

Modifying a resource
--------------------

Models validate on assignment, so you cannot put a wrong value into an
existing resource by accident:

.. doctest::

   >>> pat = Patient(id="p1")
   >>> pat.birthDate = "2001-02-03"
   >>> pat.birthDate
   datetime.date(2001, 2, 3)
   >>> pat.birthDate = "yesterday"
   Traceback (most recent call last):
   ...
   pydantic_core._pydantic_core.ValidationError: 1 validation error for Patient
   ...

To copy and change a resource without mutating the original, use Pydantic's
``model_copy``:

.. doctest::

   >>> inactive = pat.model_copy(update={"active": False})
   >>> pat.active is None, inactive.active
   (True, False)

.. warning::

   ``model_copy(update=...)`` does **not** validate the updated values. Only
   pass values you know to be valid, or re-validate with
   ``Patient.model_validate(inactive.model_dump())``.

Building without validation
---------------------------

``Model.model_construct()`` creates an instance with no validation at all.
It is useful for building a resource step by step:

.. doctest::

   >>> from fhir.resources.organization import Organization
   >>> org = Organization.model_construct()
   >>> org.name = "Acme Corporation"
   >>> org.alias = ["Acme"]
   >>> org.model_dump_json()
   '{"resourceType":"Organization","name":"Acme Corporation","alias":["Acme"]}'

.. caution::

   Validation still runs on attribute assignment, which can fail for resources
   with several required fields that are not set yet. See
   `this comment on issue #56
   <https://github.com/nazrulworld/fhir.resources/issues/56#issuecomment-784520234>`_.
   Prefer passing everything to the constructor when possible.
