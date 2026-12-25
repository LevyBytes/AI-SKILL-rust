# Retired error codes for intrinsics: E0092, E0439 and E0622

## Retired error code E0092

### Note: this error code is no longer emitted by the compiler.

An undefined atomic operation function was declared.

Erroneous code example:

```rust,ignore
#![feature(intrinsics)]
#![allow(internal_features)]

#[rustc_intrinsic]
unsafe fn atomic_foo(); // error: unrecognized atomic operation
                        //        function
```

Please check you didn't make a mistake in the function's name. All intrinsic
functions are defined in `library/core/src/intrinsics` in the Rust source code.

## Retired error code E0439

### Note: this error code is no longer emitted by the compiler.

The length of the platform-intrinsic function `simd_shuffle` wasn't specified.

Erroneous code example:

```rust,ignore
#![feature(platform_intrinsics)]

extern "platform-intrinsic" {
    fn simd_shuffle<A,B>(a: A, b: A, c: [u32; 8]) -> B;
    // error: invalid `simd_shuffle`, needs length: `simd_shuffle`
}
```

The `simd_shuffle` function needs the length of the array passed as
last parameter in its name. Example:

```rust,ignore
#![feature(platform_intrinsics)]

extern "platform-intrinsic" {
    fn simd_shuffle8<A,B>(a: A, b: A, c: [u32; 8]) -> B;
}
```

## Retired error code E0622

### Note: this error code is no longer emitted by the compiler.

An intrinsic was declared without being a function.

Erroneous code example:

```rust,ignore
#![feature(intrinsics)]
#![allow(internal_features)]

extern "C" {
    #[rustc_intrinsic]
    pub static atomic_singlethreadfence_seqcst: unsafe fn();
    // error: intrinsic must be a function
}

fn main() { unsafe { atomic_singlethreadfence_seqcst(); } }
```

An intrinsic is a function available for use in a given programming language
whose implementation is handled specially by the compiler. In order to fix this
error, just declare a function. Example:

```rust,ignore
#![feature(intrinsics)]
#![allow(internal_features)]

#[rustc_intrinsic]
pub unsafe fn atomic_singlethreadfence_seqcst(); // ok!

fn main() { unsafe { atomic_singlethreadfence_seqcst(); } }
```

Source: [`E0092.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0092.html), [`E0439.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0439.html), [`E0622.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0622.html).
