#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Watchman client for Python
Summary(pl.UTF-8):	Klient Watchmana dla Pythona
Name:		python3-pywatchman
Version:	3.0.0
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pywatchman/
Source0:	https://files.pythonhosted.org/packages/source/p/pywatchman/pywatchman-%{version}.tar.gz
# Source0-md5:	f2f2b754a7d69dc74e987e1fdf5adf65
Patch0:		pywatchman-tests.patch
URL:		https://pypi.org/project/pywatchman/
BuildRequires:	python3-devel >= 1:3.8
BuildRequires:	python3-setuptools >= 1:61.0
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.8
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package contains the Watchman client for Python.

%description -l pl.UTF-8
Ten pakiet zawiera klienta Watchmana dla Pythona.

%prep
%setup -q -n pywatchman-%{version}
%patch -P0 -p1

%build
%py3_build

%if %{with tests}
PYTHONPATH=$(readlink -f build-3/lib.*) \
%{__python3} tests/tests.py
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

# don't package sources
%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/pywatchman/*.[ch]

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%attr(755,root,root) %{_bindir}/watchman-make
%attr(755,root,root) %{_bindir}/watchman-replicate-subscription
%attr(755,root,root) %{_bindir}/watchman-wait
%dir %{py3_sitedir}/pywatchman
%{py3_sitedir}/pywatchman/*.py
%{py3_sitedir}/pywatchman/bser.cpython-*.so
%{py3_sitedir}/pywatchman/__pycache__
%{py3_sitedir}/pywatchman-%{version}-py*.egg-info
