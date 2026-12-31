.. this file is kept in the docs\source directory and COPIED to the project root directory.
.. DO NOT edit the copy in the project root directory.

balsa (logging utility)
=======================

.. image:: https://github.com/jamesabel/balsa/actions/workflows/ci.yml/badge.svg?branch=main
    :target: https://github.com/jamesabel/balsa/actions/workflows/ci.yml
    :alt: CI

.. image:: https://codecov.io/gh/jamesabel/balsa/branch/main/graph/badge.svg
    :target: https://codecov.io/gh/jamesabel/balsa
    :alt: Code coverage

.. image:: https://img.shields.io/pypi/v/balsa
    :target: https://pypi.org/project/balsa/
    :alt: PyPI version

.. image:: https://img.shields.io/pypi/pyversions/balsa
    :target: https://pypi.org/project/balsa/
    :alt: Supported Python versions

.. image:: https://img.shields.io/pypi/dm/balsa
    :target: https://pypi.org/project/balsa/
    :alt: PyPI downloads per month

.. image:: https://readthedocs.org/projects/balsa/badge/?version=latest
    :target: https://balsa.readthedocs.io/en/latest/
    :alt: Documentation status

.. image:: https://img.shields.io/pypi/l/balsa
    :target: https://github.com/jamesabel/balsa/blob/main/LICENSE
    :alt: License

Simple to use package that sets up Python logging.  With just a few lines of code get well formatted logging to the
console, log file, popup windows and exception services.

Here is a short `Presentation on Balsa <https://www.abel.co/balsa_lightening_talk.pdf>`_.

Installation
============

.. code-block:: console

    pip install balsa

Major Features
==============
- Simple to use.  Add full-featured Python logging in just a few lines of code.
- Sane default log levels.  Single `verbose` flag.  (All levels can be overridden if desired, e.g. `console_log_level`.)
- Console logging writes to stderr. GUI mode redirects stdout and stderr to the log and displays messages that meet the dialog threshold.
- Log file support. Uses `appdirs` for log file paths.
- Structured logging via `yasf.sf()` (optional - you can still use simple strings).
- `Sentry <https://sentry.io/>`_ support. Just provide your `Sentry DSN <https://docs.sentry.io/concepts/key-terms/dsn-explainer/>`_.
  Set the `BALSA_DEV` environment variable to keep development-time errors out of Sentry.
- `Sentry structured logs <https://docs.sentry.io/platforms/python/logs/>`_ support. Set `use_sentry_logs` to send log records to
  Sentry as searchable, first-class log entries (requires sentry-sdk 2.35+; sentry-sdk 3 is supported).
- Informative log message formatting (or you can change it if you like).
- ISO 8601 timestamp format (with fractional seconds).
- Cross platform (Windows, Linux, macOS).  Pure Python.
- Multiprocessing support.
- `AWS CloudWatch logs <https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html>`_ support.
  Structured logs enable `CloudWatch Logs Insights`.
- Optional error callback, e.g. to notify the user or exit on any error.
- In-memory buffer of recent log lines via `Balsa.get_string_list()`.

Simple Example
==============

.. code:: python

    from balsa import get_logger, Balsa

    application_name = 'example'

    log = get_logger(application_name)


    def main():
        balsa = Balsa(application_name, 'james abel')
        balsa.init_logger()
        log.error('my error example')


    if __name__ == '__main__':
        main()


This will yield output of this form:

.. code-block:: console

    2021-10-24T10:49:04.150790-07:00 - example - MainProcess - balsa_simple_example.py - 12 - main - ERROR - my error example

More examples are in the `examples <https://github.com/jamesabel/balsa/tree/main/examples>`_ directory.

Where did the name come from?
=============================
Balsa lumber is very soft and light, with a coarse, open grain.
The Balsa package is light weight, malleable, and open source.