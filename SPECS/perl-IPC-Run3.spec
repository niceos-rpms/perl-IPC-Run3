# RU: Спецификация для сборки Perl-модуля IPC::Run3 (версия 0.049).
# EN: Spec file for building the IPC::Run3 Perl module (version 0.049).

Name:           perl-IPC-Run3
Version:        0.049
Release:        1%{?dist}
Summary:        Perl module for running a subprocess with redirected stdin/stdout/stderr
Summary(ru):    Perl-модуль для запуска подпроцесса с перенаправлением stdin/stdout/stderr
License:        Artistic-1.0-Perl OR GPL-1.0-or-later
URL:            https://metacpan.org/pod/IPC::Run3
Source0:        https://www.cpan.org/authors/id/R/RJ/RJBS/IPC-Run3-0.049.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
IPC::Run3 provides a simple, portable API to run external commands while redirecting
stdin, stdout, and stderr to files or Perl data structures (scalars, arrays, or callbacks).
It covers common use cases of system(), backticks, and open3() without the complexity
and overhead of IPC::Run.

%description -l ru
IPC::Run3 предоставляет простой и переносимый интерфейс для запуска внешних команд
с перенаправлением stdin, stdout и stderr в файлы или структуры данных Perl (скаляры,
массивы или колбэки). Модуль закрывает большинство типичных сценариев использования
system(), обратных кавычек и open3() без сложности и избыточности IPC::Run.

%prep
%setup -q -n IPC-Run3-%{version}

%build
%{__perl} Makefile.PL
%make_build

%check
make test

%install
%make_install

# RU: Удаляем служебный мусор Perl, не нужный во время исполнения.
# EN: Remove Perl build-time litter that is not needed at runtime.
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete
find %{buildroot} -name '*.bs' -size 0 -delete

%files
%doc Changes
%{_mandir}/man3/*
%{perl_sitelib}/*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.049-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
