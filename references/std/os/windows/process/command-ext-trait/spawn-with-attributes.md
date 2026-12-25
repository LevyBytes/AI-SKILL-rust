# `std::os::windows::process::CommandExt`: `spawn_with_attributes`

```rust
fn spawn_with_attributes(
    &mut self,
    attribute_list: &ProcThreadAttributeList<'_>,
) -> Result<Child>
```

Required. Nightly-only: `windows_process_extensions_raw_attribute`.

Executes the command as a child process with the given
[`ProcThreadAttributeList`](../proc-thread-attribute-list-struct.md), returning a handle to it.

This method enables the customization of attributes for the spawned
child process on Windows systems.
Attributes offer extended configurability for process creation,
but their usage can be intricate and potentially unsafe.

## Note

By default, stdin, stdout, and stderr are inherited from the parent
process.

## Example

```rust
#![feature(windows_process_extensions_raw_attribute)]
use std::os::windows::io::AsRawHandle;
use std::os::windows::process::{CommandExt, ProcThreadAttributeList};
use std::process::Command;

# struct ProcessDropGuard(std::process::Child);
# impl Drop for ProcessDropGuard {
#     fn drop(&mut self) {
#         let _ = self.0.kill();
#     }
# }
#
let parent = Command::new("cmd").spawn()?;
let parent_process_handle = parent.as_raw_handle();
# let parent = ProcessDropGuard(parent);

const PROC_THREAD_ATTRIBUTE_PARENT_PROCESS: usize = 0x00020000;
let mut attribute_list = ProcThreadAttributeList::build()
    .attribute(PROC_THREAD_ATTRIBUTE_PARENT_PROCESS, &parent_process_handle)
    .finish()
    .unwrap();

let mut child = Command::new("cmd").spawn_with_attributes(&attribute_list)?;
#
# child.kill()?;
# Ok::<(), std::io::Error>(())
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L347).
