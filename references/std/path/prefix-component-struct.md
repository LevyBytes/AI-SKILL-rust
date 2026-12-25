# `std::path::PrefixComponent` struct

```rust
pub struct PrefixComponent<'a> { /* private fields */ }
```

`std::path::PrefixComponent`. Stable since 1.0.0.

A structure wrapping a Windows path prefix as well as its unparsed string
representation.

In addition to the parsed [`Prefix`](prefix-enum/prefix-enum.md) information returned by [`kind`](#kind),
`PrefixComponent` also holds the raw and unparsed [`OsStr`](../ffi/os-str/os-str-struct/os-str-struct.md) slice,
returned by [`as_os_str`](#as_os_str).

Instances of this `struct` can be obtained by matching against the
[`Prefix` variant](component-enum.md) on [`Component`](component-enum.md).

Does not occur on Unix.

## Examples

```rust
# if cfg!(windows) {
use std::path::{Component, Path, Prefix};
use std::ffi::OsStr;

let path = Path::new(r"c:\you\later\");
match path.components().next().unwrap() {
    Component::Prefix(prefix_component) => {
        assert_eq!(Prefix::Disk(b'C'), prefix_component.kind());
        assert_eq!(OsStr::new("c:"), prefix_component.as_os_str());
    }
    _ => unreachable!(),
}
# }
```

## `kind`

```rust
#[must_use]
pub fn kind(&self) -> Prefix<'a>
```

`impl<'a> PrefixComponent<'a>`. Stable since 1.0.0.

Returns the parsed prefix data.

See [`Prefix`](prefix-enum/prefix-enum.md)'s documentation for more information on the different
kinds of prefixes.

## `as_os_str`

```rust
#[must_use]
pub fn as_os_str(&self) -> &'a OsStr
```

`impl<'a> PrefixComponent<'a>`. Stable since 1.0.0.

Returns the raw [`OsStr`](../ffi/os-str/os-str-struct/os-str-struct.md) slice for this prefix.

## Trait implementations

```rust
impl<'a> Copy for PrefixComponent<'a>
impl<'a> Clone for PrefixComponent<'a>
impl<'a> Eq for PrefixComponent<'a>
impl<'a> Debug for PrefixComponent<'a>
impl<'a> PartialEq for PrefixComponent<'a>
impl<'a> PartialOrd for PrefixComponent<'a>
impl Ord for PrefixComponent<'_>
impl Hash for PrefixComponent<'_>
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L444).
