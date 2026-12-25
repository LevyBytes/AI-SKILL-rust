# `-Z sanitizer` compiler flag: MemTagSanitizer

MemTagSanitizer detects a similar class of errors as AddressSanitizer and HardwareAddressSanitizer, but with lower overhead suitable for use as hardening for production binaries.

MemTagSanitizer is supported on the following targets:

* `aarch64-linux-android`
* `aarch64-unknown-linux-gnu`

MemTagSanitizer requires hardware support and the `mte` target feature.
To enable this target feature compile with `-C target-feature="+mte"`.

See the [LLVM MemTagSanitizer documentation](https://llvm.org/docs/MemTagSanitizer.html) for more details.

Source: [`sanitizer`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/sanitizer.html).
