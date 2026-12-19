from pathlib import Path
from shutil import copyfile

__archinstall__version__ = 4.5

class Plugin:
    def on_install(self, installation):
        installation.add_additional_packages(["chromium", "fastfetch", "dconf", "gnome", "gnome-tweaks", "gdm"])
        target = Path(installation.target)
        for name in ("os-release", "issue"):
            dest = target / "etc" / name
            dest.unlink(missing_ok=True)
            copyfile(Path("/etc") / name, dest)
        from shutil import copytree
        copytree("/etc/dconf", target / "etc/dconf", dirs_exist_ok=True)
        for name in ("backgrounds/archcore.png", "pixmaps/archcore.png", "pixmaps/archcore-gdm.png"):
            dest = target / "usr/share" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            copyfile(Path("/usr/share") / name, dest)
        copytree("/etc/fastfetch", target / "etc/fastfetch", dirs_exist_ok=True)
        dest = target / "usr/local/bin/archcore-update"
        dest.parent.mkdir(parents=True, exist_ok=True)
        copyfile("/usr/local/bin/archcore-update", dest)
        dest.chmod(0o755)

    def on_genfstab(self, installation):
        import subprocess
        import re

        target = Path(installation.target)

        if (target / "usr/bin/dconf").exists():
            subprocess.run(
                ["arch-chroot", str(target), "dconf", "update"],
                check=True
            )

        grub = target / "etc/default/grub"
        if grub.exists():
            config = grub.read_text()
            config = re.sub(r"(?m)^GRUB_DISTRIBUTOR=.*$", "", config)
            grub.write_text(config + '\nGRUB_DISTRIBUTOR="ArchCore"\n')
            subprocess.run(
                ["arch-chroot", str(target), "grub-mkconfig",
                 "-o", "/boot/grub/grub.cfg"],
                check=True
            )


        theme = target / "usr/share/sddm/themes/breeze"
        if theme.exists():
            (theme / "theme.user").write_text(
                "[General]\n"
                "background=/usr/share/backgrounds/archcore.png\n"
                "logo=/usr/share/pixmaps/archcore.png\n"
            )
            conf = target / "etc/sddm.conf.d"
            conf.mkdir(parents=True, exist_ok=True)
            (conf / "90-archcore.conf").write_text(
                "[Theme]\nCurrent=breeze\n"
            )

        subprocess.run(["systemctl", "--root=" + str(target), "enable", "--force", "gdm.service"], check=True)
        print("ArchCore branding installed")
        key = target / "etc/archcore-signing.asc"
        copyfile("/usr/share/archcore/archcore-signing.asc", key)
        subprocess.run(["arch-chroot", str(target), "pacman-key", "--init"], check=True)
        subprocess.run(["arch-chroot", str(target), "pacman-key", "--add", "/etc/archcore-signing.asc"], check=True)
        subprocess.run(["arch-chroot", str(target), "pacman-key", "--lsign-key", "9DD967F7CAF5FCE9E77E5720DB369F2B4D018E3C"], check=True)
        conf = target / "etc/pacman.conf"
        if "[archcore]" not in conf.read_text():
            with conf.open("a") as f:
                f.write("\n" + Path("/usr/share/archcore/repository.conf").read_text())
