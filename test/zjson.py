from collections.abc import MutableMapping


class DotDict(MutableMapping):
    """
    A dictionary that supports attribute-style access:
        obj.key == obj["key"]

    Production-grade:
    - Proper AttributeError handling
    - Nested dicts auto-converted
    - Prevents overriding internal attributes
    """

    __slots__ = ("_data",)

    def __init__(self, initial=None, **kwargs):
        object.__setattr__(self, "_data", {})

        if initial:
            self.update(initial)
        if kwargs:
            self.update(kwargs)

    # ---- core dict behavior ----

    def __getitem__(self, key):
        return self._data[key]

    def __setitem__(self, key, value):
        self._data[key] = self._convert(value)

    def __delitem__(self, key):
        del self._data[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    # ---- dot access ----

    def __getattr__(self, name):
        try:
            return self._data[name]
        except KeyError:
            raise AttributeError(f"{name!r} not found") from None

    def __setattr__(self, name, value):
        # protect internal attributes
        if name in self.__slots__:
            object.__setattr__(self, name, value)
        else:
            self._data[name] = self._convert(value)

    def __delattr__(self, name):
        try:
            del self._data[name]
        except KeyError:
            raise AttributeError(f"{name!r} not found") from None

    # ---- helpers ----

    def _convert(self, value):
        """Recursively convert dicts to DotDict."""
        if isinstance(value, dict):
            return DotDict(value)
        elif isinstance(value, list):
            return [self._convert(v) for v in value]
        return value

    def to_dict(self):
        """Convert back to plain dict recursively."""
        def unwrap(v):
            if isinstance(v, DotDict):
                return {k: unwrap(val) for k, val in v.items()}
            elif isinstance(v, list):
                return [unwrap(i) for i in v]
            return v

        return unwrap(self._data)

    def __repr__(self):
        return f"DotDict({self._data!r})"



if __name__ == "__main__":
    obj = DotDict()

    obj.user = {}
    obj.user.name = "Sören"
    obj.user.age = 30

    print(obj.user.name)   # Sören
    print(obj["user"]["age"])  # 30

    # nested auto-conversion
    obj.config = {"debug": True}
    print(obj.config.debug)  # True

    # deletion
    del obj.user.age

    # convert back
    print(obj.to_dict())