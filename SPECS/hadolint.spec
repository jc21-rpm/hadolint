%global debug_package %{nil}
%global gh_user hadolint

Name:          hadolint
Version:       2.20.0
Release:       1%{?dist}
Summary:       A smarter Dockerfile linter
License:       GPL 3.0
URL:           https://github.com/%{gh_user}/%{name}
Source:        https://github.com/%{gh_user}/%{name}/releases/download/v%{version}/hadolint-Linux-x86_64

%description
A smarter Dockerfile linter that helps you build best practice Docker images.
The linter is parsing the Dockerfile into an AST and performs rules on top of
the AST. It is standing on the shoulders of ShellCheck to lint the Bash code
inside RUN instructions.

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir}
install -Dm0755 %{SOURCE0} %{buildroot}%{_bindir}/%{name}

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}

%changelog
* Thu Dec 31 2026 Jamie Curnow <jc@jc21.com> 2.20.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.20.0

* Wed Dec 30 2026 Jamie Curnow <jc@jc21.com> 2.19.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.19.0

* Mon Dec 28 2026 Jamie Curnow <jc@jc21.com> 2.18.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.18.0

* Sat Dec 19 2026 Jamie Curnow <jc@jc21.com> 2.17.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.17.0

* Tue Dec 8 2026 Jamie Curnow <jc@jc21.com> 2.16.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.16.1

* Sun Aug 2 2026 Jamie Curnow <jc@jc21.com> 2.15.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.15.1

* Fri Jul 31 2026 Jamie Curnow <jc@jc21.com> 2.15.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.15.0

* Wed Sep 3 2025 Jamie Curnow <jc@jc21.com> 2.13.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.13.1

* Thu Nov 10 2022 Jamie Curnow <jc@jc21.com> 2.12.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.12.0

* Mon Apr 4 2022 Jamie Curnow <jc@jc21.com> 2.10.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.10.0

* Fri Mar 25 2022 Jamie Curnow <jc@jc21.com> 2.9.3-1
- https://github.com/hadolint/hadolint/releases/tag/v2.9.3

* Tue Mar 22 2022 Jamie Curnow <jc@jc21.com> 2.9.2-1
- https://github.com/hadolint/hadolint/releases/tag/v2.9.2

* Thu Mar 17 2022 Jamie Curnow <jc@jc21.com> 2.9.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.9.1

* Tue Nov 30 2021 Jamie Curnow <jc@jc21.com> 2.8.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.8.1

* Fri Aug 13 2021 Jamie Curnow <jc@jc21.com> 2.6.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.6.1

* Mon Jul 5 2021 Jamie Curnow <jc@jc21.com> 2.6.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.6.0

* Mon Jun 14 2021 Jamie Curnow <jc@jc21.com> 2.5.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.5.0

* Mon May 17 2021 Jamie Curnow <jc@jc21.com> 2.4.1-1
- https://github.com/hadolint/hadolint/releases/tag/v2.4.1

* Fri May 7 2021 Jamie Curnow <jc@jc21.com> 2.4.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.4.0

* Tue Apr 27 2021 Jamie Curnow <jc@jc21.com> 2.3.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.3.0

* Tue Apr 20 2021 Jamie Curnow <jc@jc21.com> 2.2.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.2.0

* Sat Apr 3 2021 Jamie Curnow <jc@jc21.com> 2.1.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.1.0

* Thu Mar 25 2021 Jamie Curnow <jc@jc21.com> 2.0.0-1
- https://github.com/hadolint/hadolint/releases/tag/v2.0.0

* Tue Mar 2 2021 Jamie Curnow <jc@jc21.com> 1.23.0-1
- https://github.com/hadolint/hadolint/releases/tag/v1.23.0

* Tue Feb 9 2021 Jamie Curnow <jc@jc21.com> 1.22.1-1
- https://github.com/hadolint/hadolint/releases/tag/v1.22.1

* Mon Feb 8 2021 Jamie Curnow <jc@jc21.com> 1.22.0-1
- https://github.com/hadolint/hadolint/releases/tag/v1.22.0

* Tue Feb 2 2021 Jamie Curnow <jc@jc21.com> 1.21.0-1
- https://github.com/hadolint/hadolint/releases/tag/v1.21.0

* Fri Jan 29 2021 Jamie Curnow <jc@jc21.com> 1.19.0-1
- https://github.com/hadolint/hadolint/releases/tag/v1.19.0

