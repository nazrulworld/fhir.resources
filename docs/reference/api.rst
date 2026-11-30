API reference
=============

The generated models are thin: almost all behavior comes from
`fhir-core <https://github.com/nazrulworld/fhir-core>`_, which ``fhir.resources``
depends on. This page documents the public API you use day-to-day.

``fhir.resources``
------------------

.. py:module:: fhir.resources

.. autofunction:: fhir.resources.get_fhir_model_class

.. py:data:: __version__

   The package version, e.g. ``"8.4.0"``.

.. py:data:: __fhir_version__

   The FHIR version of the default (top-level) models: ``"5.0.0"``.

Base model
----------

Every resource and data type inherits from
``fhir_core.fhirabstractmodel.FHIRAbstractModel``, which itself is a
:class:`pydantic.BaseModel`. Pydantic's own methods (``model_validate``,
``model_validate_json``, ``model_copy``, ``model_fields`` …) are available too;
see the `Pydantic documentation <https://docs.pydantic.dev/latest/api/base_model/>`_.

.. autoclass:: fhir_core.fhirabstractmodel.FHIRAbstractModel
   :no-show-inheritance:
   :members: get_resource_type, has_resource_base, elements_sequence,
             summary_elements_sequence, model_dump, model_dump_json,
             model_dump_xml, model_dump_yaml, model_validate_xml,
             model_validate_yaml, get_global_model_config,
             reset_global_model_config

   .. py:method:: set_global_model_config(**overrides)
      :classmethod:

      Set ``model_config`` overrides (any :class:`pydantic.ConfigDict` key)
      applied to every FHIR model defined afterwards. Must be called before
      importing ``fhir.resources`` models; already-defined models keep their
      config. See :ref:`global-model-config`.

Type helpers
------------

.. py:module:: fhir.resources.fhirtypes

``fhir.resources.fhirtypes`` (and ``fhir.resources.R4B.fhirtypes``,
``fhir.resources.STU3.fhirtypes``) defines a ``<Name>Type`` annotation for every
resource and data type, e.g. ``PatientType``, ``HumanNameType``, and the
primitive types (``DateType``, ``IdType``, ``CodeType`` …). Use them as field
annotations in your own Pydantic models; see :doc:`../guide/pydantic-integration`.

Global constraints
------------------

``fhir_core.constraints`` holds process-wide settings, see
:doc:`../guide/configuration`:

``TYPES_ID_MAX_LENGTH``
   Maximum length of an ``id``. Default ``255``.
``TYPES_STRING_ALLOW_EMPTY_STR``
   Allow ``""`` as a ``string`` value. Default ``False``.
``HAS_XML_SUPPORT`` / ``HAS_YAML_SUPPORT``
   Whether ``lxml`` / ``PyYAML`` are installed.
