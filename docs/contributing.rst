.. include:: ../CONTRIBUTING.rst

Building this documentation
---------------------------

The documentation lives in ``docs/`` and is built with Sphinx:

.. code-block:: console

   $ pip install -e ".[all]" -r docs/requirements.txt
   $ make -C docs html       # output in docs/_build/html
   $ make -C docs doctest    # run every example in the docs
   $ make -C docs livehtml   # auto-rebuild while editing (needs sphinx-autobuild)

Every push to ``main`` publishes the site to GitHub Pages through
``.github/workflows/docs.yaml``. Pull requests build the docs and run the
doctests, but do not publish.
