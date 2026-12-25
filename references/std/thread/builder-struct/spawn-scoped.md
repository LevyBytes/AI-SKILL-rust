# `Builder`: `spawn_scoped`

```rust
pub fn spawn_scoped<'scope, 'env, F, T>(
    self,
    scope: &'scope Scope<'scope, 'env>,
    f: F,
) -> Result<ScopedJoinHandle<'scope, T>>
where
    F: FnOnce() -> T + Send + 'scope,
    T: Send + 'scope,
```

`impl Builder`. Stable since 1.63.0.

Spawns a new scoped thread using the settings set through this `Builder`.

Unlike [`Scope::spawn`](../scope-struct.md#spawn), this method yields an [`io::Result`](../../../core/io/result-alias.md) to
capture any failure to create the thread at the OS level.

## Panics

Panics if a thread name was set and it contained null bytes.

## Example

```rust
use std::thread;

let mut a = vec![1, 2, 3];
let mut x = 0;

thread::scope(|s| {
    thread::Builder::new()
        .name("first".to_string())
        .spawn_scoped(s, ||
    {
        println!("hello from the {:?} scoped thread", thread::current().name());
        // We can borrow `a` here.
        dbg!(&a);
    })
    .unwrap();
    thread::Builder::new()
        .name("second".to_string())
        .spawn_scoped(s, ||
    {
        println!("hello from the {:?} scoped thread", thread::current().name());
        // We can even mutably borrow `x` here,
        // because no other threads are using it.
        x += a[0] + a[2];
    })
    .unwrap();
    println!("hello from the main thread");
});

// After the scope, we can modify and access our variables again:
a.push(4);
assert_eq!(x, a.len());
```

Source: [`scoped.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/scoped.rs#L256).
