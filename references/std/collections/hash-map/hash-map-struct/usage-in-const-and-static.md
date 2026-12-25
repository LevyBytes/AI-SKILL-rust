# `HashMap` in `const` and `static`

## Usage in `const` and `static`

As explained above, `HashMap` is randomly seeded: each `HashMap` instance uses a different seed,
which means that `HashMap::new` normally cannot be used in a `const` or `static` initializer.

However, if you need to use a `HashMap` in a `const` or `static` initializer while retaining
random seed generation, you can wrap the `HashMap` in [`LazyLock`](../../../sync/lazy-lock-struct/lazy-lock-struct.md).

Alternatively, you can construct a `HashMap` in a `const` or `static` initializer using a different
hasher that does not rely on a random seed. **Be aware that a `HashMap` created this way is not
resistant to HashDoS attacks!**

```rust
use std::collections::HashMap;
use std::hash::{BuildHasherDefault, DefaultHasher};
use std::sync::{LazyLock, Mutex};

// HashMaps with a fixed, non-random hasher
const NONRANDOM_EMPTY_MAP: HashMap<String, Vec<i32>, BuildHasherDefault<DefaultHasher>> =
    HashMap::with_hasher(BuildHasherDefault::new());
static NONRANDOM_MAP: Mutex<HashMap<String, Vec<i32>, BuildHasherDefault<DefaultHasher>>> =
    Mutex::new(HashMap::with_hasher(BuildHasherDefault::new()));

// HashMaps using LazyLock to retain random seeding
const RANDOM_EMPTY_MAP: LazyLock<HashMap<String, Vec<i32>>> =
    LazyLock::new(HashMap::new);
static RANDOM_MAP: LazyLock<Mutex<HashMap<String, Vec<i32>>>> =
    LazyLock::new(|| Mutex::new(HashMap::new()));
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L245).
