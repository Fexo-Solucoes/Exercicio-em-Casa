#!/usr/bin/env python
"""Arquivo usado para executar os comandos do Django."""
import os
import sys


def main():
    # Informa ao Django onde está o arquivo principal de configurações.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
