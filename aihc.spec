%define debug_package %{nil}

%bcond prod 0

%global forgeurl https://github.com/ai-haskell-compiler/aihc
%global version0 0.3.7
# %%global commit 8bd92d14c9ccf1afc16857df23ec1f3d70bdb990
%forgemeta

%global ghc_major 9.12

Name:           aihc
# use -p for pre
Version:        %{forgeversion}
Release:        1%{?dist}
Summary:        AI Haskell Compiler

License:        Unlicense
URL:            https://docs.aihc.app/
Source0:        %{forgesource}
Source1:        aihc.sh

BuildRequires:  cabal-install
# for check
BuildRequires:  clang
BuildRequires:  ghc%{?ghc_major}
BuildRequires:  zlib-devel
Requires:       clang

%description
AIHC is a Haskell compiler that AI models write.
It compiles Haskell source code to native machine code,
to LLVM IR, and to WebAssembly.


%prep
%forgesetup
# %%autopatch -p1


%build
cabal update
cabal build %{?with_prod:-O2} -w %{_bindir}/ghc-%{ghc_major} exe:aihc


%install
mkdir -p %{buildroot}%{_libexecdir}
strip -s -o %{buildroot}%{_libexecdir}/aihc dist-newstyle/build/%{_arch}-linux/ghc-$(ghc%{?ghc_major:-%ghc_major} --numeric-version)/aihc-%{version0}/x/aihc/%{?with_prod:opt}/build/aihc/aihc

%global aihc_datadir %{_datadir}/aihc
mkdir -p %{buildroot}%{aihc_datadir}/
cp -pr core-libs %{buildroot}%{aihc_datadir}

mkdir -p %{buildroot}%{_bindir}
install -p %{SOURCE1} %{buildroot}%{_bindir}/aihc

%check
%ifnarch x86_64
%define target --target llvm
%endif
%{buildroot}%{_libexecdir}/aihc build %{?target} examples/hello-world/Main.hs -o hello-world
./hello-world


%files
%license LICENSE
%doc README.md examples
%{_bindir}/aihc
%{_libexecdir}/aihc
%{aihc_datadir}


%changelog
* Sun Dec 13 2026 Jens Petersen <petersen@redhat.com> - 0.3.7-1
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.6...v0.3.7

* Fri Dec 11 2026 Jens Petersen <petersen@redhat.com> - 0.3.6-1
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.5...v0.3.6

* Wed Dec 09 2026 Jens Petersen <petersen@redhat.com> - 0.3.5-1
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.4...v0.3.5
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.3...v0.3.4

* Fri Dec 04 2026 Jens Petersen <petersen@redhat.com> - 0.3.3-1
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.2...v0.3.3
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.1...v0.3.2

* Mon Nov 30 2026 Jens Petersen <petersen@redhat.com> - 0.3.1-1
- update to 0.3.1
- https://github.com/ai-haskell-compiler/aihc/compare/v0.3.0...v0.3.1

* Fri Nov 27 2026 Jens Petersen <petersen@redhat.com> - 0.3.0-1
- update to 0.3.0
- https://github.com/ai-haskell-compiler/aihc/compare/v0.2.1...v0.3.0
- https://github.com/ai-haskell-compiler/aihc/compare/v0.2.0...v0.2.1

* Tue Nov 17 2026 Jens Petersen <petersen@redhat.com> - 0.2.0-1
- update to 0.2.0

* Tue Nov 17 2026 Jens Petersen <petersen@redhat.com> - 0.2.0~20261117gitddbee0c-0.1
- update to 0.2-pre snapshot using forge macros

* Tue Nov 17 2026 Jens Petersen <petersen@redhat.com> - 0.1.0-0.3
- check needs clang
- include core-libs

* Sun Nov 15 2026 Jens Petersen <petersen@redhat.com> - 0.1.0-0.2
- initial package
