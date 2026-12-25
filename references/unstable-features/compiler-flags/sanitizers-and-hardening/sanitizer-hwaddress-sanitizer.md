# `-Z sanitizer` compiler flag: HWAddressSanitizer and KernelHWAddressSanitizer

## HWAddressSanitizer

HWAddressSanitizer is a newer variant of AddressSanitizer that consumes much
less memory.

HWAddressSanitizer is supported on the following targets:

* `aarch64-linux-android`
* `aarch64-unknown-linux-gnu`

See the [Clang HWAddressSanitizer documentation](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html) for more details.

### Example

Heap buffer overflow:

```rust
fn main() {
    let xs = vec![0, 1, 2, 3];
    let _y = unsafe { *xs.as_ptr().offset(4) };
}
```

```shell
$ rustc main.rs -Zsanitizer=hwaddress -Clinker=aarch64-linux-gnu-gcc
-Clink-arg=-fuse-ld=lld --target aarch64-unknown-linux-gnu
```

The full example is in [sanitizer-hwaddress-sanitizer-example.sh](../../../../assets/unstable-features/sanitizer-hwaddress-sanitizer-example.sh), 46 lines.

## KernelHWAddressSanitizer

KernelHWAddressSanitizer is the kernel version of [HWAddressSanitizer](#hwaddresssanitizer),
which achieves the same purpose but is designed for bare-metal environments.

HWAddressSanitizer is supported on the `aarch64*-unknown-none` and
`aarch64*-unknown-none-softfloat` targets.

See the [Clang HWAddressSanitizer documentation](https://clang.llvm.org/docs/HardwareAssistedAddressSanitizerDesign.html) for more details.

Source: [`sanitizer`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/sanitizer.html).
