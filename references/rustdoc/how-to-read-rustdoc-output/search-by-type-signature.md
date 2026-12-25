# Searching by type signature

If you know more specifically what the function you want to look at does,
or you want to know how to get from one type to another,
Rustdoc can search by more than one type at once in the parameters and return
value. Multiple parameters are separated by `,` commas, and the return value
is written with after a `->` arrow.

Before describing the syntax in more detail, here's a few sample searches of
the standard library and functions that are included in the results list:

| Query | Results |
|-------|---------|
| [`usize -> vec`](../../alloc/vec/vec-struct/vec-struct.md) | `slice::repeat` and `Vec::with_capacity` |
| [`vec, vec -> bool`](../../alloc/vec/vec-struct/vec-struct.md) | `Vec::eq` |
| [`option<T>, fnonce -> option<U>`](../../alloc/vec/vec-struct/vec-struct.md) | `Option::map` and `Option::and_then` |
| [`option<T>, (fnonce (T) -> bool) -> option<T>`](../../alloc/vec/vec-struct/vec-struct.md) | `Option::filter` |
| [`option<T>, (T -> bool) -> option<T>`](../../alloc/vec/vec-struct/vec-struct.md) | `Option::filter` |
| [`option -> default`](../../alloc/vec/vec-struct/vec-struct.md) | `Option::unwrap_or_default` |
| [`stdout, [u8]`](../../alloc/vec/vec-struct/vec-struct.md) | `Stdout::write` |
| [`any -> !`](../../alloc/vec/vec-struct/vec-struct.md) | `panic::panic_any` |
| [`vec::intoiter<T> -> [T]`](../../alloc/vec/vec-struct/vec-struct.md) | `IntoIter::as_slice` and `IntoIter::next_chunk` |
| [`iterator<T>, fnmut -> T`](../../std/std-crate-and-what-its-documentation-contains.md) | `Iterator::reduce` and `Iterator::find` |

## Non-functions in type-based search

Certain items that are not functions are treated as though they
were a semantically equivalent function.

For example, struct fields are treated as though they were getter methods.
This means that a search for `CpuidResult -> u32` will show
the `CpuidResult::eax` field in the results.

Additionally, `const` and `static` items are treated as nullary functions,
so `-> u32` will match `u32::MAX`.

Source: [`search`](https://doc.rust-lang.org/1.100.1/rustdoc/read-documentation/search.html#searching-by-type-signature).
