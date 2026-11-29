#!/usr/bin/env python3
"""Define la clase BaseGeometry."""


class BaseGeometry:
    """Clase base para figuras geométricas."""

    def area(self):
        """Lanza excepción porque el área aún no está definida."""
        raise Exception("area() is not implemented")

    def integer_validator(self, name, value):
        """Valida que value sea un número entero mayor que 0."""
        # Rechaza booleanos porque bool hereda de int en Python.
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")
        # Exige un valor estrictamente positivo.
        if value <= 0:
            raise ValueError(f"{name} must be greater than 0")
