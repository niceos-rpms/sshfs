Name:           sshfs
Version:        3.7.5
Release:        1%{?dist}
Summary:        Filesystem for mounting remote filesystems over SSH
Summary(ru):    Файловая система для монтирования удалённых файловых систем по SSH

License:        GPL-2.0-only
URL:            https://github.com/libfuse/sshfs
Source0:        https://github.com/libfuse/sshfs/releases/download/sshfs-%{version}/sshfs-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  fuse-devel
BuildRequires:  glib-devel
BuildRequires:  meson
BuildRequires:  openssh

Requires:       fuse
Requires:       glib
Requires:       openssh

%description
sshfs (Secure Shell FileSystem) is a FUSE-based filesystem that allows mounting
remote directories over SSH. It provides convenient access to files on remote
hosts using standard local file tools while relying on SSH for secure transport.

%description -l ru
sshfs (Secure Shell FileSystem) — файловая система на базе FUSE, позволяющая
монтировать удалённые каталоги по SSH. Это удобный способ доступа к файлам на
удалённых серверах с использованием стандартных локальных инструментов, при этом
безопасность передачи данных обеспечивается протоколом SSH.

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
/usr/bin/sshfs
/usr/sbin/mount.fuse.sshfs
/usr/sbin/mount.sshfs
/usr/share/man/man1/sshfs.1.gz

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.7.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
