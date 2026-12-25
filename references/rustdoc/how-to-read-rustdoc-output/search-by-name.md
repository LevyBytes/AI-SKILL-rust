# Searching by name or path

## Rustdoc search

Typing in the search bar instantly searches the available documentation,
matching either the name and path of an item, or a function's approximate
type signature.

## Search By Name

To search by the name of an item (items include modules, types, traits,
functions, and macros), write its name or path. As a special case, the parts
of a path that normally get divided by `::` double colons can instead be
separated by spaces. For example:

  * [`vec new`](../../alloc/vec/vec-struct/vec-struct.md) and [`vec::new`](../../alloc/vec/vec-struct/vec-struct.md) both show the function `std::vec::Vec::new`
    as a result.
  * [`vec`](../../alloc/vec/vec-struct/vec-struct.md), [`vec vec`](../../alloc/vec/vec-struct/vec-struct.md), [`std::vec`](../../alloc/vec/vec-struct/vec-struct.md), and [`std::vec::Vec`](../../alloc/vec/vec-struct/vec-struct.md) all include the struct
    `std::vec::Vec` itself in the results (and all but the last one also
    include the module in the results).

As a quick way to trim down the list of results, there's a drop-down selector
below the search input, labeled "Results in \[std\]". Clicking it can change
which crate is being searched.

Rustdoc uses a fuzzy matching function that can tolerate typos for this,
though it's based on the length of the name that's typed in, so a good example
of how this works would be [`HahsMap`](../../std/collections/hash-map/hash-map-struct/hash-map-struct.md). To avoid this, wrap the item in quotes,
searching for `"HahsMap"` (in this example, no results will be returned).

### Tabs in the Search By Name interface

In fact, using [`HahsMap`](../../std/collections/hash-map/hash-map-struct/hash-map-struct.md) again as the example, it tells you that you're
using "In Names" by default, but also lists two other tabs below the crate
drop-down: "In Parameters" and "In Return Types".

These two tabs are lists of functions, defined on the closest matching type
to the search (for `HahsMap`, it loudly auto-corrects to `hashmap`). This
auto-correct only kicks in if nothing is found that matches the literal.

These tabs are not just methods. For example, searching the alloc crate for
[`Layout`](../../alloc/alloc-crate.md) also lists functions that accept layouts even though they're
methods on the allocator or free functions.

Source: [`search`](https://doc.rust-lang.org/1.100.1/rustdoc/read-documentation/search.html).
