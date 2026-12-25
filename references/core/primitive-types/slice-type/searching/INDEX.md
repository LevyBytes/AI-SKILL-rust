# `slice`: searching, prefixes and suffixes

- Open when testing whether any element equals a value, in a slice that is not sorted. [`slice`: `contains`](contains.md).
- Open when testing a slice for a prefix or suffix, including the empty one. [`slice`: `starts_with` and `ends_with`](starts-with-and-ends-with.md).
- Open when removing elements from the front or back only if they match, with `None` when they do not. [`slice`: `strip_prefix` and `strip_suffix`](strip-prefix-and-strip-suffix.md).
- Open when removing a matching prefix and suffix together, such as an opening and a closing delimiter. [`slice`: `strip_circumfix`](strip-circumfix.md).
- Open when removing an optional prefix or suffix and getting the slice unchanged when it is absent. [`slice`: `trim_prefix` and `trim_suffix`](trim-prefix-and-trim-suffix.md).
- Open when finding a value or its insertion point in a sorted slice by the order of the elements themselves. [`slice`: `binary_search`](binary-search.md).
- Open when finding an element in a slice that is sorted by a comparator or by one field. [`slice`: `binary_search_by` and `binary_search_by_key`](binary-search-by-and-binary-search-by-key.md).
- Open when finding the first index where a predicate turns false in a slice that is already divided by it. [`slice`: `partition_point`](partition-point.md).
- Open when recovering the index of an element from a reference into the slice, by address and not by value. [`slice`: `element_offset`](element-offset.md).
- Open when recovering the index range of a part from the borrowed subslice, by address and not by value. [`slice`: `subslice_range`](subslice-range.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
