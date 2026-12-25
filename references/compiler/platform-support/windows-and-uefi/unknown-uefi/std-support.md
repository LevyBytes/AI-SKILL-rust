# `*-unknown-uefi`: Rust std for UEFI

This section contains information on how to use std on UEFI.

## Build std

The building std part is pretty much the same as the official [docs](../../../../compiler-development/getting-started/where-to-start.md).
The linker that should be used is `rust-lld`. Here is a sample `bootstrap.toml`:

```toml
[rust]
lld = true
```

Then just build using `x.py`:

```sh
./x.py build --target x86_64-unknown-uefi --stage 1
```

Alternatively, it is possible to use the `build-std` feature. However, you must use a toolchain which has the UEFI std patches.
Then just build the project using the following command:

```sh
cargo build --target x86_64-unknown-uefi -Zbuild-std=std,panic_abort
```

## Implemented features

### alloc

- Implemented using `EFI_BOOT_SERVICES.AllocatePool()` and `EFI_BOOT_SERVICES.FreePool()`.
- Passes all the tests.
- Currently uses `EfiLoaderData` as the `EFI_ALLOCATE_POOL->PoolType`.

### cmath

- Provided by compiler-builtins.

### env

- Just some global constants.

### locks

- The provided locks should work on all standard single-threaded UEFI implementations.

### os_str

- While the strings in UEFI should be valid UCS-2, in practice, many implementations just do not care and use UTF-16 strings.
- Thus, the current implementation supports full UTF-16 strings.

### stdio

- Uses `Simple Text Input Protocol` and `Simple Text Output Protocol`.
- Note: UEFI uses CRLF for new line. This means Enter key is registered as CR instead of LF.

### args

- Uses `EFI_LOADED_IMAGE_PROTOCOL->LoadOptions`

Source: [`unknown-uefi`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/unknown-uefi.html#rust-std-for-uefi).
