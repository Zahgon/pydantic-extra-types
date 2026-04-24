"""The `pydantic_extra_types.isin` module provides functionality to receive and validate ISIN.

ISIN (International Securities Identification Number) is a 12-character alphanumeric code
that uniquely identifies a security. This module provides an ISIN type for Pydantic models.
"""

from __future__ import annotations

from typing import Any

from pydantic import GetCoreSchemaHandler
from pydantic_core import PydanticCustomError, core_schema


def _isin_to_digits(isin: str) -> str:
    """Convert ISIN characters to a numeric representation.

    Letters are converted as A=10, ..., Z=35.

    Args:
        isin: The ISIN value to convert.

    Returns:
        A string containing only digits.
    """
    pass


def _validate_isin_check_digit(isin: str) -> bool:
    """Validate ISIN check digit using the Luhn algorithm.

    Args:
        isin: The full ISIN value in uppercase.

    Returns:
        Whether the ISIN check digit is valid.
    """
    pass


class ISIN(str):
    """Represents an ISIN and provides methods for validation and serialization.

    ```py
    from pydantic import BaseModel

    from pydantic_extra_types.isin import ISIN


    class Security(BaseModel):
        isin: ISIN


    security = Security(isin='US0378331005')
    print(security)
    # > isin='US0378331005'
    ```
    """

    @classmethod
    def __get_pydantic_core_schema__(
        cls,
        source: type[Any],
        handler: GetCoreSchemaHandler,
    ) -> core_schema.CoreSchema:
        """Return a Pydantic CoreSchema with the ISIN validation.

        Args:
            source: The source type to be converted.
            handler: The handler to get the CoreSchema.

        Returns:
            A Pydantic CoreSchema with the ISIN validation.
        """
        return core_schema.with_info_after_validator_function(
            cls._validate,
            core_schema.str_schema(strip_whitespace=True),
        )

    @classmethod
    def _validate(cls, __input_value: str, _: Any) -> ISIN:
        """Validate an ISIN from the provided str value.

        Args:
            __input_value: The str value to be validated.
            _: The source type to be converted.

        Returns:
            The validated ISIN.

        Raises:
            PydanticCustomError: If the ISIN is not valid.
        """
        pass

    @staticmethod
    def validate_isin_format(value: str) -> None:
        """Validate ISIN format from the provided str value.

        Args:
            value: The str value representing the ISIN.

        Raises:
            PydanticCustomError: If the ISIN is not valid.
        """
        pass
