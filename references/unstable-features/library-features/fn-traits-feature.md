# `fn_traits` library feature

The tracking issue for this feature is [#29625](https://github.com/rust-lang/rust/issues/29625)

See Also: [`unboxed_closures`](../language-features/async-const-and-coroutines/unboxed-closures-feature.md)

----

The `fn_traits` feature allows for implementation of the [`Fn*`](../../core/ops/closure-traits/fn-trait.md) traits
for creating custom closure-like types.

```rust
#![feature(unboxed_closures)]
#![feature(fn_traits)]

struct Adder {
    a: u32
}

impl FnOnce<(u32, )> for Adder {
    type Output = u32;
    extern "rust-call" fn call_once(self, b: (u32, )) -> Self::Output {
        self.a + b.0
    }
}

fn main() {
    let adder = Adder { a: 3 };
    assert_eq!(adder(2), 5);
}
```

Source: [`fn-traits`](https://doc.rust-lang.org/1.100.1/unstable-book/library-features/fn-traits.html).
