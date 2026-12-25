# Item filters such as `mod:` and `macro:`, and the full query grammar

## Item filtering

Names in the search interface can be prefixed with an item type followed by a
colon (such as `mod:`) to restrict the results to just that kind of item. Also,
searching for `println!` will search for a macro named `println`, just like
searching for `macro:println` does. The complete list of available filters is
given under the ? Help area, and in the detailed syntax below.

Item filters can be used in both name-based and type signature-based searches.

## Search query syntax

The full example is in [item-filters-and-query-syntax-example.txt](../../../assets/rustdoc/item-filters-and-query-syntax-example.txt), 68 lines.

Source: [`search`](https://doc.rust-lang.org/1.100.1/rustdoc/read-documentation/search.html#item-filtering).
