#!/usr/bin/env bash
# shellcheck disable=SC2034

iso_name="archcore"
iso_label="ARCHCORE_01"
iso_publisher="ArchCore Linux"
iso_application="ArchCore Linux Live"
iso_version="0.1"
install_dir="arch"
bootmodes=('bios.syslinux'
           'uefi.systemd-boot')
pacman_conf="pacman.conf"
airootfs_image_type="squashfs"
airootfs_image_tool_options=("-comp" "zstd" "-Xcompression-level" "3" "-b" "1M")
bootstrap_tarball_compression=('zstd' '-c' '-T0' '--auto-threads=logical' '--long' '-19')
kernel_params_aarch64="clk_ignore_unused pd_ignore_unused arm64.nopauth"
file_permissions=(
  ["/etc/shadow"]="0:0:400"
  ["/root"]="0:0:750"
  ["/root/.automated_script.sh"]="0:0:755"
  ["/root/.gnupg"]="0:0:700"
  ["/usr/local/bin/choose-mirror"]="0:0:755"
  ["/usr/local/bin/Installation_guide"]="0:0:755"
  ["/usr/local/bin/livecd-sound"]="0:0:755"
)

file_permissions["/usr/local/bin/archcore-install"]="0:0:755"
file_permissions["/usr/local/bin/archcore-update"]="0:0:755"
