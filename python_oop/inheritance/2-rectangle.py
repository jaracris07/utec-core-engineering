#!/usr/bin/env python3
"""Define la clase completa Rectangle a partir de BaseGeometry."""

BaseGeometry = __import__('base_geometry').BaseGeometry


class Rectangle(BaseGeometry):
    """Representa un rectángulo con área y representación en cadena."""

    def __init__(self, width, height):
        """Inicializa width y height como atributos privados validados."""
        self.integer_validator("width", width)
        self.integer_validator("height", height)
        self.__width = width
        self.__height = height

    def area(self):
        """Calcula y devuelve el área del rectángulo."""
        return self.__width * self.__height

    def __str__(self):
        """Devuelve la descripción en formato [Rectangle] <width>/<height>."""
        return f"[Rectangle] {self.__width}/{self.__height}"
