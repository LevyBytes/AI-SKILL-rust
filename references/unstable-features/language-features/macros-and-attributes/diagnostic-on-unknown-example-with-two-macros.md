# `diagnostic_on_unknown` language feature: Example with two cooperating macros

Consider the following pair of macros, one which creates a hidden module with a constant and another that reads it.

```rust
#![feature(macro_metavar_expr, macro_attr)]

macro_rules! instrument {
    attr() { $vis:vis fn $fn_name:ident ($($arg_name:ident : $arg_ty:ty),*) $(-> $ret:ty)? $body:block } => {
        $vis fn $fn_name ($($arg_name:$arg_ty),*) $(-> $ret)? $body
        #[doc(hidden)]
        $vis mod $fn_name {
            pub const LEN: usize = ${ count($arg_name) };
        }
    }
}

macro_rules! count_args {
    ($name:ident) => {{
        $name::LEN
    }}
}

#[instrument]
fn add(a: u8, b: u8) -> u8 {
    a + b
}

fn main() {
    let n = count_args!(add);
    println!("`add` has {n} arguments");
}
```

If the `#[instrument]` macro is omitted it will emit this confusing error:

```text
error[E0433]: cannot find module or crate `add` in this scope
  --> src/main.rs:25:25
   |
25 |     let n = count_args!(add);
   |                         ^^^ function `add` is not a crate or module
```

`#[diagnostic::on_unknown]` can be used to customize this error message:

```rust,edition2018,compile_fail,E0432
#![feature(diagnostic_on_unknown)]
# #![feature(macro_metavar_expr, macro_attr)]
#
# #[allow(unused_macros)]
# macro_rules! instrument {
#     attr() { $vis:vis fn $fn_name:ident ($($arg_name:ident : $arg_ty:ty),*) $(-> $ret:ty)? $body:block } => {
#         $vis fn $fn_name ($($arg_name:$arg_ty),*) $(-> $ret)? $body
#         #[doc(hidden)]
#         $vis  mod $fn_name {
#             pub const LEN: usize = ${ count($arg_name) };
#         }
#     }
# }

macro_rules! count_args {
    ($name:ident) => {{
        #[diagnostic::on_unknown(
            message = "cannot count arguments of `{Unresolved}`",
            label = "`{Unresolved}` is not a function decorated \
                    with the `#[instrument]` macro"
        )]
        use $name::LEN as length;
        length
    }}
}

// #[instrument]
fn add(a: u8, b: u8) -> u8 {
  a + b
}

fn main() {
    let n = count_args!(add);
    println!("`add` has {n} arguments");
}
```

This produces:

```text
error[E0432]: cannot count arguments of `add`
  --> src/main.rs:33:25
   |
33 |     let n = count_args!(add);
   |                         ^^^ `add` is not a function decorated with
   |                              the `#[instrument]` macro
   |
   = note: unresolved import `add`
```

Source: [`diagnostic-on-unknown`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/diagnostic-on-unknown.html).
