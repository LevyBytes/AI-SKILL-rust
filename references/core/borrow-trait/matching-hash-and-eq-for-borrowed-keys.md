# `Borrow`: why the key and its borrowed form must hash alike

Instead, the `get` method is generic over the type of the underlying key
data, called `Q` in the method signature above. It states that `K`
borrows as a `Q` by requiring that `K: Borrow<Q>`. By additionally
requiring `Q: Hash + Eq`, it signals the requirement that `K` and `Q`
have implementations of the `Hash` and `Eq` traits that produce identical
results.

The implementation of `get` relies in particular on identical
implementations of `Hash` by determining the key’s hash bucket by calling
`Hash::hash` on the `Q` value even though it inserted the key based on
the hash value calculated from the `K` value.

As a consequence, the hash map breaks if a `K` wrapping a `Q` value
produces a different hash than `Q`. For instance, imagine you have a
type that wraps a string but compares ASCII letters ignoring their case:

```rust
pub struct CaseInsensitiveString(String);

impl PartialEq for CaseInsensitiveString {
    fn eq(&self, other: &Self) -> bool {
        self.0.eq_ignore_ascii_case(&other.0)
    }
}

impl Eq for CaseInsensitiveString { }
```

Because two equal values need to produce the same hash value, the
implementation of `Hash` needs to ignore ASCII case, too:

```rust
# use std::hash::{Hash, Hasher};
# pub struct CaseInsensitiveString(String);
impl Hash for CaseInsensitiveString {
    fn hash<H: Hasher>(&self, state: &mut H) {
        for c in self.0.as_bytes() {
            c.to_ascii_lowercase().hash(state)
        }
    }
}
```

Can `CaseInsensitiveString` implement `Borrow<str>`? It certainly can
provide a reference to a string slice via its contained owned string.
But because its `Hash` implementation differs, it behaves differently
from `str` and therefore must not, in fact, implement `Borrow<str>`.
If it wants to allow others access to the underlying `str`, it can do
that via `AsRef<str>` which doesn’t carry any extra requirements.

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/borrow.rs#L158).
