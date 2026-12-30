# Fedora and openSUSE. packaging/obs/prepare.sh puts the version in, and makes the source archive.
%global upstream 0

Name:           workspace-wallpapers
Version:        0
Release:        1%{?dist}
Summary:        Pictures for the desktop Workspace
License:        CC-BY-4.0
URL:            https://github.com/workspace-desktop/wallpapers
Source0:        workspace-wallpapers-v%{upstream}.tar.zst
BuildArch:      noarch
BuildRequires:  zstd

%description
The photos that Workspace shows on the desktop and offers in Settings. README.md names
the people who took them.

%prep
%autosetup -n workspace-wallpapers-v%{upstream}

%build

%install
packaging/stage.sh %{buildroot}

%files
%license LICENSE
%doc README.md
%dir %{_datadir}/workspace
%{_datadir}/workspace/wallpapers
