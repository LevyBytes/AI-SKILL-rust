# `mir!` macro

```rust
pub macro mir{
        $(type RET = $ret_ty:ty ;)?
        $(let $local_decl:ident $(: $local_decl_ty:ty)? ;)*
        $(debug $dbg_name:ident => $dbg_data:expr ;)*

        {
            $($entry:tt)*
        }

        $(
            $block_name:ident $(($block_cleanup:ident))? = {
                $($block:tt)*
            }
        )*
    } {
    ...
}
```

`std::intrinsics::mir::mir`, also `core::intrinsics::mir::mir`. Nightly-only: `custom_mir`.

Macro for generating custom MIR.

See the module documentation for syntax details. This macro is not magic - it only transforms
your MIR into something that is easier to parse in the compiler.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L551).
