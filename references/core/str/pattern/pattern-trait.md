# `std::str::pattern::Pattern` trait: which types are patterns and what they match

`std::str::pattern::Pattern`, also `core::str::pattern::Pattern`.

```rust
pub trait Pattern: Sized
```

Nightly-only: `pattern`.

A string pattern.

A `Pattern` expresses that the implementing type
can be used as a string pattern for searching in a [`&str`](../../primitive-types/str-type/str-type.md).

For example, both `'a'` and `"aa"` are patterns that
would match at index `1` in the string `"baaaab"`.

The trait itself acts as a builder for an associated
[`Searcher`](searcher-trait.md) type, which does the actual work of finding
occurrences of the pattern in a string.

Depending on the type of the pattern, the behavior of methods like
[`str::find`](../../primitive-types/str-type/searching/find-and-rfind.md#find) and [`str::contains`](../../primitive-types/str-type/searching/contains-starts-with-and-ends-with.md#contains) can change. The table below describes
some of those behaviors.

| Pattern type             | Match condition                           |
|--------------------------|-------------------------------------------|
| `&str`                   | is substring                              |
| `char`                   | is contained in string                    |
| `&[char]`                | any char in slice is contained in string  |
| `F: FnMut(char) -> bool` | `F` returns `true` for a char in string   |
| `&&str`                  | is substring                              |
| `&String`                | is substring                              |

## Examples

```rust
// &str
assert_eq!("abaaa".find("ba"), Some(1));
assert_eq!("abaaa".find("bac"), None);

// char
assert_eq!("abaaa".find('a'), Some(0));
assert_eq!("abaaa".find('b'), Some(1));
assert_eq!("abaaa".find('c'), None);

// &[char; N]
assert_eq!("ab".find(&['b', 'a']), Some(0));
assert_eq!("abaaa".find(&['a', 'z']), Some(0));
assert_eq!("abaaa".find(&['c', 'd']), None);

// &[char]
assert_eq!("ab".find(&['b', 'a'][..]), Some(0));
assert_eq!("abaaa".find(&['a', 'z'][..]), Some(0));
assert_eq!("abaaa".find(&['c', 'd'][..]), None);

// FnMut(char) -> bool
assert_eq!("abcdef_z".find(|ch| ch > 'd' && ch < 'y'), Some(4));
assert_eq!("abcddd_z".find(|ch| ch > 'd' && ch < 'y'), None);
```

### Implementation for `F`

```rust
impl<F> Pattern for F where F: FnMut(char) -> bool
```

Nightly-only: `pattern`.

Searches for [`char`](../../primitive-types/char-type/char-type.md)s that match the given predicate.

#### Examples

```rust
assert_eq!("Hello world".find(char::is_uppercase), Some(0));
assert_eq!("Hello world".find(|c| "aeiou".contains(c)), Some(1));
```

### Implementation for `&'c &'b str`

```rust
impl<'b, 'c> Pattern for &'c &'b str
```

Nightly-only: `pattern`.

Delegates to the `&str` impl.

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L99).
