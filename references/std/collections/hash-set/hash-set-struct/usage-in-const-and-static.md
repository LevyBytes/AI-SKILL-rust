# `HashSet` in `const` and `static`

## Usage in `const` and `static`

Like `HashMap`, `HashSet` is randomly seeded: each `HashSet` instance uses a different seed,
which means that `HashSet::new` cannot be used in const context. To construct a `HashSet` in the
initializer of a `const` or `static` item, you will have to use a different hasher that does not
involve a random seed, as demonstrated in the following example. **A `HashSet` constructed this
way is not resistant against HashDoS!**

```rust
use std::collections::HashSet;
use std::hash::{BuildHasherDefault, DefaultHasher};
use std::sync::Mutex;

const EMPTY_SET: HashSet<String, BuildHasherDefault<DefaultHasher>> =
    HashSet::with_hasher(BuildHasherDefault::new());
static SET: Mutex<HashSet<String, BuildHasherDefault<DefaultHasher>>> =
    Mutex::new(HashSet::with_hasher(BuildHasherDefault::new()));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L126).
