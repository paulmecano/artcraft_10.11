PhotoCraft v0.25.0 for macOS 10.13 (December 30, 2026)
Software targeted by the user: PhotoCraft (the launcher is not the goal). Kit delivered: photocraft-macos-10.13.zip (patch.py, construire.sh, GitHub workflow).
Fixes: 10.13 deployment target; winit (theme, 10.14 API); rustls-platform-verifier (SecTrustEvaluate); automatic updates disabled on macOS.
Status: `cargo check` of photocraft + photocraft-cli (--features heif) succeeded for x86_64-apple-darwin. No linking (no Apple SDK here), no DMG produced, nothing tested on 10.13. Next step: run the GitHub workflow, then test on the Mac; report any errors.
Update, January 1, 2027: the user reports that it works. Published at https://github.com/paulmecano/artcraft_10.13/ (contents not verified). Mac GPU: Metal GPUFamily1 v3.
