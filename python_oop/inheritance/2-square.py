#!/usr/bin/env python3
"""Define la clase Square con representación en cadena."""

Square = __import__('1-square').Square


class Square(Square):
    """Extiende Square para devolver su descripción en formato [Square]."""

    def __str__(self):
        """Devuelve la descripción [Square] <width>/<height>."""
        return f"[Square] {self._Square__size}/{self._Square__size}"
