# Keyword `in`

Iterate over a series of values with [`for`](for-keyword.md).

The expression immediately following `in` must implement the [`IntoIterator`](../../book/functional-language-features-iterators/performance-in-loops-vs-iterators.md) trait.

## Literal Examples:

   * `for _ in 1..3 {}` - Iterate over an exclusive range up to but excluding 3.
   * `for _ in 1..=3 {}` - Iterate over an inclusive range up to and including 3.

(Read more about [range patterns](../../language/patterns/range-pattern-forms-and-bounds.md))

The other use of `in` is with the keyword `pub`. It allows users to declare an item as visible
only within a given scope.

## Literal Example:

   * `pub(in crate::outer_mod) fn outer_mod_visible_fn() {}` - fn is visible in `outer_mod`

Starting with the 2018 edition, paths for `pub(in path)` must start with `crate`, `self` or
`super`. The 2015 edition may also use paths starting with `::` or modules from the crate root.

For more information, see the [Reference](../../language/names/pub-in-path-pub-crate-and-pub-super.md#pubin-path-pubcrate-pubsuper-and-pubself).

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L809).
