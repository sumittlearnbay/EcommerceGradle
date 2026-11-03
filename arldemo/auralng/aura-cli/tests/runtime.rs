use std::process::Command;
use std::fs;

fn compile_and_run(file_path: &str) -> String {
    let aurac_output = Command::new("cargo")
        .args(&["run", "--bin", "aurac", file_path])
        .output()
        .expect("Failed to execute aurac");

    if !aurac_output.status.success() {
        return String::from_utf8_lossy(&aurac_output.stderr).to_string();
    }

    let aurabc_file = file_path.replace(".aura", ".aurabc");
    let aura_output = Command::new("cargo")
        .args(&["run", "--bin", "aura", &aurabc_file])
        .output()
        .expect("Failed to execute aura");

    String::from_utf8_lossy(&aura_output.stdout).to_string()
}

#[test]
fn test_stack_frames() {
    let source = r#"
        fn foo() {
            let x = 1;
            println(x.toString());
        }

        fn main() {
            let x = 2;
            foo();
            println(x.toString());
        }
    "#;
    fs::write("tests/stack_frames.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/stack_frames.aura");
    assert!(output.contains("1"));
    assert!(output.contains("2"));
}

#[test]
fn test_object_allocation() {
    let source = r#"
        entity Person {
            name: String,
            age: Int
        }

        fn main() {
            let p = Person { name: "Aura", age: 1 };
            println(p.name);
            println(p.age.toString());
        }
    "#;
    fs::write("tests/object_allocation.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/object_allocation.aura");
    assert!(output.contains("Aura"));
    assert!(output.contains("1"));
}

#[test]
fn test_global_variables() {
    let source = r#"
        let x = 1;

        fn main() {
            println(x.toString());
        }
    "#;
    fs::write("tests/global_variables.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/global_variables.aura");
    assert!(output.contains("1"));
}
