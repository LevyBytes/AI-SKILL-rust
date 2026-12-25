# Keyword `type`

Define an [alias](../../language/items/type-aliases.md) for an existing type.

The syntax is `type Name = ExistingType;`.

## Examples

`type` does **not** create a new type:

```rust
type Meters = u32;
type Kilograms = u32;

let m: Meters = 3;
let k: Kilograms = 3;

assert_eq!(m, k);
```

A type can be generic:

```rust
# use std::sync::{Arc, Mutex};
type ArcMutex<T> = Arc<Mutex<T>>;
```

In traits, `type` is used to declare an [associated type](../../language/items/associated-items/associated-type-declarations-and-definitions.md):

```rust
trait Iterator {
    // associated type declaration
    type Item;
    fn next(&mut self) -> Option<Self::Item>;
}

struct Once<T>(Option<T>);

impl<T> Iterator for Once<T> {
    // associated type definition
    type Item = T;
    fn next(&mut self) -> Option<Self::Item> {
        self.0.take()
    }
}
```

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1977).
