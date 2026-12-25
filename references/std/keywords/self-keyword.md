# Keyword `self`

The receiver of a method, or the current module.

`self` is used in two situations: referencing the current module and marking
the receiver of a method.

In paths, `self` can be used to refer to the current module, either in a
[`use`](use-keyword.md) statement or in a path to access an element:

```rust
# #![allow(unused_imports)]
use std::io::{self, Read};
```

Is functionally the same as:

```rust
# #![allow(unused_imports)]
use std::io;
use std::io::Read;
```

Using `self` to access an element in the current module:

```rust
# #![allow(dead_code)]
# fn main() {}
fn foo() {}
fn bar() {
    self::foo()
}
```

`self` as the current receiver for a method allows to omit the parameter
type most of the time. With the exception of this particularity, `self` is
used much like any other parameter:

The full example is in [self-keyword-example.rs](../../../assets/std/self-keyword-example.rs), 45 lines.

Note that this automatic conversion when calling `foo.method()` is not
limited to the examples above. See the [Reference](../../language/items/associated-items/methods-and-the-type-of-self.md) for more information.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1381).
