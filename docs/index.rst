fhir.resources
==============

.. rst-class:: lead

   Pydantic-powered Python models for every HL7® FHIR® resource and data type —
   R5, R4B and STU3 — with validation, JSON, XML and YAML built in.

.. container:: badges

   .. image:: https://img.shields.io/pypi/v/fhir.resources.svg
      :target: https://pypi.org/project/fhir.resources/
      :alt: PyPI version

   .. image:: https://img.shields.io/pypi/pyversions/fhir.resources.svg
      :target: https://pypi.org/project/fhir.resources/
      :alt: Supported Python versions

   .. image:: https://static.pepy.tech/personalized-badge/fhir-resources?period=total&units=international_system&left_color=black&right_color=green&left_text=Downloads
      :target: https://pepy.tech/project/fhir-resources
      :alt: Downloads

   .. image:: https://img.shields.io/badge/license-BSD-blue.svg
      :target: https://github.com/nazrulworld/fhir.resources/blob/main/LICENSE
      :alt: BSD license

.. code-block:: console

   $ pip install fhir.resources

.. doctest::

   >>> from fhir.resources.patient import Patient
   >>> patient = Patient.model_validate({
   ...     "resourceType": "Patient",
   ...     "id": "p001",
   ...     "name": [{"family": "Smith", "given": ["Adam"]}],
   ...     "birthDate": "1985-06-12",
   ... })
   >>> patient.name[0].family
   'Smith'
   >>> patient.birthDate
   datetime.date(1985, 6, 12)
   >>> patient.model_dump_json()
   '{"resourceType":"Patient","id":"p001","name":[{"family":"Smith","given":["Adam"]}],"birthDate":"1985-06-12"}'

.. grid:: 1 2 2 3
   :gutter: 3
   :class-container: feature-grid

   .. grid-item-card:: Every resource, every release
      :link: reference/catalogue/index
      :link-type: doc

      All FHIR R5 resources and data types by default, plus R4B and STU3 as
      sub-packages. Generated directly from the official StructureDefinitions.

   .. grid-item-card:: Validation you can trust
      :link: guide/validation
      :link-type: doc

      Types, cardinality, required elements, ``value[x]`` choice rules and
      primitive formats are checked when a model is built.

   .. grid-item-card:: JSON, XML and YAML
      :link: guide/serialization
      :link-type: doc

      Round-trip FHIR JSON natively; XML (with optional XSD validation) and
      YAML through optional extras.

   .. grid-item-card:: Pydantic V2 inside
      :link: guide/pydantic-integration
      :link-type: doc

      Every model is a pydantic ``BaseModel``. Use them as FastAPI request and
      response types, subclass them, add your own validators.

   .. grid-item-card:: Primitive extensions
      :link: guide/extensions
      :link-type: doc

      Full support for ``_element`` extensions on primitive values, including
      the ``data-absent-reason`` pattern.

   .. grid-item-card:: Summary mode & comments
      :link: guide/summary-and-comments
      :link-type: doc

      Serialize only ``_summary`` elements, and keep or strip
      ``fhir_comments`` on demand.

Where next?
-----------

* New here? Start with :doc:`getting-started/installation` and the
  :doc:`getting-started/quickstart`.
* Upgrading? Read the :doc:`migration` guide and the :doc:`changelog`.
* Looking for a specific resource? Browse the :doc:`reference/catalogue/index`.

.. toctree::
   :caption: Getting started
   :hidden:

   getting-started/installation
   getting-started/quickstart
   getting-started/fhir-versions

.. toctree::
   :caption: User guide
   :hidden:

   guide/creating-resources
   guide/validation
   guide/serialization
   guide/extensions
   guide/summary-and-comments
   guide/pydantic-integration
   guide/configuration

.. toctree::
   :caption: Reference
   :hidden:

   reference/catalogue/index
   reference/api
   reference/naming

.. toctree::
   :caption: Project
   :hidden:

   migration
   changelog
   contributing
   authors
   license
   GitHub <https://github.com/nazrulworld/fhir.resources>
   PyPI <https://pypi.org/project/fhir.resources/>

----

.. rst-class:: trademark

   HL7®, FHIR® and the FHIR® flame logo are registered trademarks of
   `Health Level Seven International <https://www.hl7.org/legal/trademarks.cfm>`_.
   This project is not affiliated with or endorsed by HL7.
