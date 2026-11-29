#!/usr/bin/env python3
"""Define la clase BaseGeometry."""


class BaseGeometry:
    """Clase base para figuras geométricas."""

    def area(self):
        """Lanza una excepción porque el cálculo del área aún no está implementado."""
        raise Exception("area() is not implemented")

    def integer_validator(self, name, value):
        """Valida que value sea un número entero mayor que 0."""
        # Se usa type(value) is not int para rechazar booleanos (como True o False),
        # ya que bool hereda de int en Python.
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")
        # Verifica que el entero sea estrictamente positivo.
        if value <= 0:
            raise ValueError(f"{name} must be greater than 0")
  