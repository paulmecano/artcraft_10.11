PhotoCraft 0.25.0 for macOS 10.13

Unofficial build kit that adapts PhotoCraft to macOS 10.13 High Sierra. Not affiliated with the PhotoCraft authors.

Requirements
An Intel Mac running macOS 10.13
Metal support (Apple menu > About This Mac > System Report > Graphics/Displays)
Build it

The app is built on GitHub's Mac runners, so nothing needs to be installed on your computer.

Fork this repository.
Open the Actions tab and enable workflows if asked.
Select PhotoCraft pour macOS 10.13, then click Run workflow.
When the run finishes, download the PhotoCraft-macos-10.13 artifact at the bottom of the run page. It is a zip file containing the DMG.
Install
Open the DMG and drag PhotoCraft to Applications.
On first launch, right-click the app and choose Open, because it is not signed with an Apple developer certificate.
Changes from the official version
Minimum macOS version lowered from 11.0 to 10.13
Window theme defaults to light when the system cannot report it
HTTPS certificates are checked with an older Apple function
Screen names are not read on systems older than 10.15, which fixes a display profile warning at startup
Update checks are disabled, so the official version does not replace this one
License

PhotoCraft is released under the MIT or Apache 2.0 license.
