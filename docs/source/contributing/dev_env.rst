======================================
Setting up the development environment
======================================

Before building the code, please ensure the dependencies are installed:

- GTK: >=3.18
- VTE: 2.91
- ``libkeybinder3``

See full list of dependencies on the :ref:`Dependencies` page.

The following section describes how to install these dependencies on some systems, please be
aware it might not be applicable to yours directly.

Install System dependencies
===========================

Ubuntu
------

Execute the following command to bootstrap all needed system dependencies:

.. code-block:: bash

    $ ./scripts/bootstrap-dev-debian.sh

Fedora
------

Execute:

.. code-block:: bash

    $ ./scripts/bootstrap-dev-fedora.sh

Arch Linux
----------

Execute:

.. code-block:: bash

    $ ./scripts/bootstrap-dev-arch.sh

Build and install from source
=============================

After installing the system dependencies, run these commands from the root
of the checkout to install Guake system-wide.

.. code-block:: bash

    $ make
    $ sudo make install

Neither command uses the Pipenv environment, so a failure in the Pipenv
step of ``make dev`` does not prevent a system build. Start the installed
copy with ``guake``. To pick up changes to the source, build and install
again.

On Arch Linux and its derivatives, check the installation prefix in the
:doc:`FAQ <../user/faq>`. See :doc:`../user/installing` for removal and
reinstallation instructions.

Run from the checkout with Pipenv
=================================

To work on Guake without reinstalling it after each edit, use ``make dev``
to prepare the development environment and install the Git hook.
Then use ``make run`` to launch Guake from the checkout through Pipenv.

.. code-block:: bash

    $ make dev
    $ sudo make install-schemas
    $ make run

To select a specific Python interpreter, pass ``PYTHON_INTERPRETER``
when setting up the environment, for example with
``make dev PYTHON_INTERPRETER=python3.11``.

Git hook
========

This project uses `pre-commit <https://pre-commit.com/>` to automatically execute some codestyle tools. It should be automatically installed by the ``make dev`` command, you can use ``make style`` if you want to run it manually. If you want to pass more options, you can use:

.. code-block:: bash

    $ pipenv run pre-commit run --all-files
