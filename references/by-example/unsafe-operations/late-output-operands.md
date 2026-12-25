# Late output operands: `lateout` and `inlateout`

The Rust compiler is conservative with its allocation of operands. It is assumed that an `out`
can be written at any time, and can therefore not share its location with any other argument.
However, to guarantee optimal performance it is important to use as few registers as possible,
so they won't have to be saved and reloaded around the inline assembly block.
To achieve this Rust provides a `lateout` specifier. This can be used on any output that is
written only after all inputs have been consumed. There is also an `inlateout` variant of this
specifier.

Here is an example where `inlateout` *cannot* be used in `release` mode or other optimized cases:

```rust
# #[cfg(target_arch = "x86_64")] {
use std::arch::asm;

let mut a: u64 = 4;
let b: u64 = 4;
let c: u64 = 4;
unsafe {
    asm!(
        "add {0}, {1}",
        "add {0}, {2}",
        inout(reg) a,
        in(reg) b,
        in(reg) c,
    );
}
assert_eq!(a, 12);
# }
```

In unoptimized cases (e.g. `Debug` mode), replacing `inout(reg) a` with `inlateout(reg) a` in the
above example can continue to give the expected result. However, with `release` mode or other
optimized cases, using `inlateout(reg) a` can instead lead to the final value `a = 16`, causing the
assertion to fail.

This is because in optimized cases, the compiler is free to allocate the same register for inputs
`b` and `c` since it knows that they have the same value. Furthermore, when `inlateout` is used, `a`
and `c` could be allocated to the same register, in which case the first `add` instruction would
overwrite the initial load from variable `c`. This is in contrast to how using `inout(reg) a`
ensures a separate register is allocated for `a`.

However, the following example can use `inlateout` since the output is only modified after all input
registers have been read:

```rust
# #[cfg(target_arch = "x86_64")] {
use std::arch::asm;

let mut a: u64 = 4;
let b: u64 = 4;
unsafe {
    asm!("add {0}, {1}", inlateout(reg) a, in(reg) b);
}
assert_eq!(a, 8);
# }
```

As you can see, this assembly fragment will still work correctly if `a` and `b` are assigned to the same register.

Source: [`asm`](https://doc.rust-lang.org/1.100.1/rust-by-example/unsafe/asm.html#late-output-operands).
