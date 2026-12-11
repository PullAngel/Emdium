//! Incrusta el icono en el ejecutable de Windows. El `.res` está versionado y
//! lo regenera `scripts/generate-icon.py`: no hacen falta dependencias.

fn main() {
    println!("cargo:rerun-if-changed=assets/icon/emdium.res");
    println!("cargo:rerun-if-changed=build.rs");
    let var = |name: &str| std::env::var(name).unwrap_or_default();
    if var("CARGO_CFG_TARGET_OS") == "windows" && var("CARGO_CFG_TARGET_ENV") == "msvc" {
        println!(
            "cargo:rustc-link-arg-bins={}/assets/icon/emdium.res",
            var("CARGO_MANIFEST_DIR")
        );
    }
}
