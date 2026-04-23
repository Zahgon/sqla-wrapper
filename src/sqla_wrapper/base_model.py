import typing as t

from sqlalchemy import inspect


__all__ = ("BaseModel", )


class BaseModel:
    def fill(self, **attrs: t.Any) -> t.Any:
        """Fill the object with the values of the attrs dict."""
        pass

    def __repr__(self) -> str:
        output = ["<", self.__class__.__name__, f" #{id(self)}"]
        for attr in self._iter_attrs():
            output.append(f"\n {self._repr_attr(attr)}")
        output.append(">")
        return "".join(output)

    def _iter_attrs(self) -> t.Generator:
        pass

    def _repr_attr(self, attr: t.Any) -> str:
        pass
