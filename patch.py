#!/usr/bin/env python3
"""Adapte PhotoCraft v0.25.0 à macOS 10.13. Usage : patch.py <dossier-des-sources>"""
import json, pathlib, re, shutil, subprocess, sys

src = pathlib.Path(sys.argv[1]).resolve()

def sub(rel, old, new, count=1):
    p = src / rel
    s = p.read_text(encoding="utf-8")
    if s.count(old) != count:
        sys.exit(f"patch impossible : {rel} ({s.count(old)} occurrence(s) de {old!r}, attendu {count})")
    p.write_text(s.replace(old, new), encoding="utf-8")

# Copies locales des deux bibliothèques à corriger.
meta = json.loads(subprocess.check_output(["cargo", "metadata", "--format-version", "1", "--locked"], cwd=src))
for name in ("winit", "rustls-platform-verifier"):
    manifest = next(p["manifest_path"] for p in meta["packages"] if p["name"] == name)
    shutil.copytree(pathlib.Path(manifest).parent, src / "vendor" / name,
                    ignore=shutil.ignore_patterns("target", ".git"))

# 1. Version minimale déclarée.
sub("packaging/macos/package.sh", "MACOSX_DEPLOYMENT_TARGET=11.0", "MACOSX_DEPLOYMENT_TARGET=10.13")
sub("packaging/macos/Info.plist.in",
    "<key>LSMinimumSystemVersion</key>\n  <string>11.0</string>",
    "<key>LSMinimumSystemVersion</key>\n  <string>10.13</string>")

# 2. Utiliser les copies corrigées.
cargo = src / "Cargo.toml"
s = cargo.read_text(encoding="utf-8")
s, n = re.subn(r'(?m)^winit = \{ git = .*$', 'winit = { path = "vendor/winit" }\n'
               'rustls-platform-verifier = { path = "vendor/rustls-platform-verifier" }', s)
members = 'members = ["crates/*", "apps/*", "xtask"]'
if n != 1 or s.count(members) != 1:
    sys.exit("patch impossible : Cargo.toml")
cargo.write_text(s.replace(members, members + '\nexclude = ["vendor"]'), encoding="utf-8")

# 3. Thème de fenêtre : bestMatchFromAppearancesWithNames n'existe qu'à partir de 10.14.
sub("vendor/winit/src/platform_impl/macos/window_delegate.rs",
    "pub fn appearance_to_theme(appearance: &NSAppearance) -> Theme {\n",
    "pub fn appearance_to_theme(appearance: &NSAppearance) -> Theme {\n"
    "    if !appearance.respondsToSelector(sel!(bestMatchFromAppearancesWithNames:)) {\n"
    "        return Theme::Light;\n"
    "    }\n")

# 4. Certificats HTTPS : SecTrustEvaluateWithError n'existe qu'à partir de 10.14.
#    SecTrustEvaluate est tout aussi strict : seuls "Proceed" et "Unspecified" passent.
v = src / "vendor/rustls-platform-verifier/src/verification/apple.rs"
sub("vendor/rustls-platform-verifier/src/verification/apple.rs",
    "        let trust_error = match trust_evaluation.evaluate_with_error() {",
    """        #[cfg(target_os = "macos")]
        {
            use security_framework::trust::TrustResult;
            #[allow(deprecated)]
            let result = trust_evaluation.evaluate();
            return match result {
                Ok(r) if r == TrustResult::PROCEED || r == TrustResult::UNSPECIFIED => Ok(()),
                other => Err(invalid_certificate(format!("certificat refusé : {other:?}"))),
            };
        }

        #[cfg(not(target_os = "macos"))]
        let trust_error = match trust_evaluation.evaluate_with_error() {""")
s = v.read_text(encoding="utf-8")
a = s.index("        let err_code = trust_error.code();")
b = s.index('invalid_certificate(format!("{trust_error}: {err_code}")));', a)
end = s.index("\n    }\n", s.index("\n", b) + 1)
v.write_text(s[:a] + '        #[cfg(not(target_os = "macos"))]\n        {\n' + s[a:end] + "\n        }" + s[end:],
             encoding="utf-8")

# 5. Pas de mise à jour automatique : elle remplacerait cette version par l'officielle (11.0).
sub("crates/ui-egui/src/updates_ui.rs",
    "updater: stable_updater(crate::os_window::selected_identity(), || {",
    'updater: stable_updater(crate::os_window::selected_identity().filter(|_| !cfg!(target_os = "macos")), || {')

# Met Cargo.lock à jour pour les copies locales (le script officiel compile avec --locked).
subprocess.check_call(["cargo", "metadata", "--format-version", "1"], cwd=src, stdout=subprocess.DEVNULL)
print("correctifs appliqués")
