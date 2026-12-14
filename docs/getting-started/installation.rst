Installation
============

Requirements
------------

* Python 3.10 or newer (tested up to 3.14).
* `fhir-core <https://pypi.org/project/fhir-core/>`_ ≥ 1.1.12 and
  `pydantic <https://docs.pydantic.dev/>`_ V2 — installed automatically.

Install from PyPI
-----------------

.. tab-set::

   .. tab-item:: pip

      .. code-block:: console

         $ pip install fhir.resources

   .. tab-item:: uv

      .. code-block:: console

         $ uv add fhir.resources

   .. tab-item:: poetry

      .. code-block:: console

         $ poetry add fhir.resources

Optional extras
---------------

JSON support is always available. XML and YAML need one extra dependency each:

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Extra
     - Installs
     - Enables
   * - ``xml``
     - `lxml <https://lxml.de/>`_
     - :meth:`model_dump_xml` / :meth:`model_validate_xml`, XSD validation.
   * - ``yaml``
     - `PyYAML <https://pyyaml.org/>`_
     - :meth:`model_dump_yaml` / :meth:`model_validate_yaml`.
   * - ``all``
     - both of the above
     - everything.

.. code-block:: console

   $ pip install "fhir.resources[all]"

Development version
-------------------

To work on the library itself, clone the repository and install it in
editable mode with the development extras:

.. code-block:: console

   $ git clone https://github.com/nazrulworld/fhir.resources.git
   $ cd fhir.resources
   $ pip install -e ".[dev]"

See :doc:`../contributing` for running the tests and regenerating models.

Check the installation
----------------------

.. doctest::

   >>> import fhir.resources
   >>> fhir.resources.__fhir_version__
   '5.0.0'
