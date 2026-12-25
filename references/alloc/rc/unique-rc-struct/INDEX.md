# `std::rc::UniqueRc` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `UniqueRc`, a uniquely owned `Rc`. [`std::rc::UniqueRc` struct](unique-rc-struct.md).
- Open when a value should be mutable while it is set up and shared later, in the global or a given allocator. [`UniqueRc`: creating one with `new`, `try_new`, `new_in` and `try_new_in`](new-try-new-and-allocator-variants.md).
- Open when a uniquely owned value will not be shared after all and is needed by value. [`UniqueRc`: taking the value out with `unwrap` and `unwrap_with_allocator`](unwrap-and-unwrap-with-allocator.md).
- Open when a closure, possibly fallible, turns the uniquely owned value into another one. [`UniqueRc`: transforming the value with `map` and `try_map`](map-and-try-map.md).
- Open when cyclic data is built: weak pointers come first and upgrade only after conversion to an `Rc`. [`UniqueRc`: `downgrade` for weak references and `into_rc` for sharing](into-rc-and-downgrade.md).
- Open when uninitialized memory has been filled, or is about to be. [`UniqueRc`: finishing a `MaybeUninit` value with `write` and `assume_init`](write-and-assume-init.md).
- Open when two uniquely owned pointers are compared with `==` or `!=`. [`UniqueRc`: equality with `PartialEq`](impl-partial-eq.md).
- Open when two uniquely owned pointers are compared and the result may be `None`. [`UniqueRc`: `PartialOrd` and `partial_cmp`](partial-ord-and-partial-cmp.md).
- Open when two uniquely owned pointers are compared by the order of their inner values. [`UniqueRc`: the operators `<`, `<=`, `>` and `>=`](less-and-greater-operators.md).
- Open when uniquely owned pointers are sorted by their values. [`UniqueRc`: total ordering with `Ord`](impl-ord.md).
- Open when a bound or conversion depends on which traits `UniqueRc` implements. [Traits implemented by `UniqueRc`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
