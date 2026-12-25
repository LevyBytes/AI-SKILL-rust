# `hexagon-unknown-qurt`: C interoperability

## Cross-compilation toolchains and C code

This target requires the proprietary [Hexagon SDK toolchain for C interoperability](https://softwarecenter.qualcomm.com/catalog/item/Hexagon_SDK):

- **Sample SDK Path**: `/opt/Hexagon_SDK/6.3.0.0/`
- **Toolchain**: Use `hexagon-clang` from the Hexagon SDK
- **Libraries**: Link against QuRT system libraries as needed

### C Interoperability Example

```rust
// lib.rs
#![no_std]
extern crate std;

#[unsafe(no_mangle)]
pub extern "C" fn rust_function() -> i32 {
    // Your Rust code here
    42
}

fn main() {
    // Example usage
    let result = rust_function();
    assert_eq!(result, 42);
}
```

```c
// wrapper.c
extern int rust_function(void);

int main() {
    return rust_function();
}
```

The target supports both static linking for standalone applications and dynamic
linking for modular architectures, making it flexible for various QuRT
deployment scenarios.

Source: [`hexagon-unknown-qurt`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-qurt.html#cross-compilation-toolchains-and-c-code).
