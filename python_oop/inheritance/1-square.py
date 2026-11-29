#!/usr/bin/env python3
"""Define la clase Square a partir de Rectangle."""

Rectangle = __import__('2-rectangle').Rectangle


class Square(Rectangle):
    """Representa un cuadrado heredando de Rectangle."""

    def __init__(self, size):
        """Inicializa el cuadrado validando size."""
        self.integer_validator("size", size)
        super().__init__(size, size)
        self.__size = size

    def area(self):
        """Calcula y devuelve el área del cuadrado."""
        return super().area()
