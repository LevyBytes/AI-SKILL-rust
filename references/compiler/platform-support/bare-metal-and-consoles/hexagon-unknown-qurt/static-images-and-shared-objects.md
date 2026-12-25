# `hexagon-unknown-qurt`: static images and user-loadable shared objects

## Static Image Targeting

For static executables that run directly on QuRT, use the default target
configuration with additional linker flags:

```sh
# Build a static executable for QuRT
cargo rustc --target hexagon-unknown-qurt -- \
    -C link-args="-static -nostdlib" \
    -C link-args="-L/opt/Hexagon_SDK/6.3.0.0/rtos/qurt/computev69/lib" \
    -C link-args="-lqurt -lc"
```

This approach is suitable for:

- Standalone QuRT applications
- System-level services
- Boot-time initialization code
- Applications that need deterministic memory layout

## User-Loadable Shared Object Targeting

For shared libraries that can be dynamically loaded by QuRT applications:

```sh
# Build a shared object for QuRT
cargo rustc --target hexagon-unknown-qurt \
    --crate-type=cdylib -- \
    -C link-args="-shared -fPIC" \
    -C link-args="-L/opt/Hexagon_SDK/6.3.0.0/rtos/qurt/computev69/lib"
```

This approach is suitable for:

- Plugin architectures
- Runtime-loadable modules
- Libraries shared between multiple applications
- Code that needs to be updated without system restart

## Configuration Options

The target can be customized for different use cases:

### For Static Images

```toml
# In .cargo/config.toml
[target.hexagon-unknown-qurt]
rustflags = [
    "-C", "link-args=-static",
    "-C", "link-args=-nostdlib",
    "-C", "target-feature=-small-data"
]
```

### For Shared Objects

```toml
# In .cargo/config.toml
[target.hexagon-unknown-qurt]
rustflags = [
    "-C", "link-args=-shared",
    "-C", "link-args=-fPIC",
    "-C", "relocation-model=pic"
]
```

Source: [`hexagon-unknown-qurt`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-qurt.html#static-image-targeting).
