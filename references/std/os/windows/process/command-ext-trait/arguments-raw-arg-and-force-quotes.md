# `std::os::windows::process::CommandExt`: command lines with `raw_arg` and `force_quotes`

## `raw_arg`

```rust
fn raw_arg<S: AsRef<OsStr>>(&mut self, text_to_append_as_is: S) -> &mut Command
```

Required. Stable since 1.62.0.

Append literal text to the command line without any quoting or escaping.

This is useful for passing arguments to applications that don't follow
the standard C run-time escaping rules, such as `cmd.exe /c`.

### Batch files

Note the `cmd /c` command line has slightly different escaping rules than batch files
themselves. If possible, it may be better to write complex arguments to a temporary
`.bat` file, with appropriate escaping, and simply run that using:

```rust,no_run
# use std::process::Command;
# let temp_bat_file = "";
# #[allow(unused)]
let output = Command::new("cmd").args(["/c", &format!("\"{temp_bat_file}\"")]).output();
```

### Example

Run a batch script using both trusted and untrusted arguments.

```rust,no_run
#[cfg(windows)]
// `my_script_path` is a path to known bat file.
// `user_name` is an untrusted name given by the user.
fn run_script(
    my_script_path: &str,
    user_name: &str,
) -> Result<std::process::Output, std::io::Error> {
    use std::io::{Error, ErrorKind};
    use std::os::windows::process::CommandExt;
    use std::process::Command;

    // Create the command line, making sure to quote the script path.
    // This assumes the fixed arguments have been tested to work with the script we're using.
    let mut cmd_args = format!(r#""{my_script_path}" "--features=[a,b,c]""#);

    // Make sure the user name is safe. In particular we need to be
    // cautious of ascii symbols that cmd may interpret specially.
    // Here we only allow alphanumeric characters.
    if !user_name.chars().all(|c| c.is_alphanumeric()) {
        return Err(Error::new(ErrorKind::InvalidInput, "invalid user name"));
    }

    // now we have validated the user name, let's add that too.
    cmd_args.push_str(" --user ");
    cmd_args.push_str(user_name);

    // call cmd.exe and return the output
    Command::new("cmd.exe")
        .arg("/c")
        // surround the entire command in an extra pair of quotes, as required by cmd.exe.
        .raw_arg(&format!("\"{cmd_args}\""))
        .output()
}
````

## `force_quotes`

```rust
fn force_quotes(&mut self, enabled: bool) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_force_quotes`.

Forces all arguments to be wrapped in quote (`"`) characters.

This is useful for passing arguments to [MSYS2/Cygwin](https://github.com/msys2/MSYS2-packages/issues/2176) based
executables: these programs will expand unquoted arguments containing
wildcard characters (`?` and `*`) by searching for any file paths
matching the wildcard pattern.

Adding quotes has no effect when passing arguments to programs
that use [msvcrt](https://msdn.microsoft.com/en-us/library/17w5ykft.aspx). This includes programs built with both
MinGW and MSVC.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L268).
