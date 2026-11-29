#!/usr/bin/env python3
"""Define la clase Rectangle a partir de BaseGeometry."""

BaseGeometry = __import__('base_geometry').BaseGeometry


class Rectangle(BaseGeometry):
    """Representa un rectángulo validado con BaseGeometry."""

    def __init__(self, width, height):
        """Inicializa width y height como atributos privados validados."""
        self.integer_validator("width", width)
        self.integer_validator("height", height)
        self.__width = width
        self.__height = height
