Resource catalogue
==================

Every resource and complex data type available in ``fhir.resources``, per FHIR
release. These pages are generated from the installed code at build time, so
they are always complete. Each name links to its page in the official HL7
specification, which documents every element.

.. grid:: 1 1 3 3
   :gutter: 3

   .. grid-item-card:: R5 · 5.0.0
      :link: r5
      :link-type: doc

      The default release. ``fhir.resources.*``

   .. grid-item-card:: R4B · 4.3.0
      :link: r4b
      :link-type: doc

      ``fhir.resources.R4B.*``

   .. grid-item-card:: STU3 · 3.0.2
      :link: stu3
      :link-type: doc

      ``fhir.resources.STU3.*``

Primitive types (``string``, ``date``, ``code`` …) are not models. They are
mapped to Python values (``str``, :class:`datetime.date` …) and validated by
``fhir_core.types``. For Python attribute names that differ from the FHIR
names, see :doc:`../naming`.

.. toctree::
   :hidden:

   r5
   r4b
   stu3
