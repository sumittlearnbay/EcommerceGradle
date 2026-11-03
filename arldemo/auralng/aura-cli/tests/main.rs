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
fn test_while_loop() {
    let source = r#"
        fn main() {
            let i = 0;
            while i < 5 {
                println(i.toString());
                i = i + 1;
            }
        }
    "#;
    fs::write("tests/while_loop.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/while_loop.aura");
    assert!(output.contains("0"));
    assert!(output.contains("1"));
    assert!(output.contains("2"));
    assert!(output.contains("3"));
    assert!(output.contains("4"));
}

#[test]
fn test_for_loop() {
    let source = r#"
        fn main() {
            let my_list = List<Int>();
            my_list.add(1);
            my_list.add(2);
            my_list.add(3);
            for i in my_list {
                println(i.toString());
            }
        }
    "#;
    fs::write("tests/for_loop.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/for_loop.aura");
    assert!(output.contains("1"));
    assert!(output.contains("2"));
    assert!(output.contains("3"));
}

#[test]
fn test_enum() {
    let source = r#"
        enum Color {
            Red,
            Green,
            Blue
        }

        fn main() {
            let my_color = Color::Green;
            println(my_color.toString());
        }
    "#;
    fs::write("tests/enum.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/enum.aura");
    assert!(output.contains("Green"));
}

#[test]
fn test_match() {
    let source = r#"
        fn main() {
            let x = 2;
            match x {
                1 => println("one"),
                2 => println("two"),
                3 => println("three")
            }
        }
    "#;
    fs::write("tests/match.aura", source).expect("Unable to write file");
    let output = compile_and_run("tests/match.aura");
    assert!(output.contains("two"));
}
