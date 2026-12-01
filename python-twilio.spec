Name:		python-twilio
Version:	9.10.9
Release:	1
Summary:	Twilio API client and TwiML generator
License:	MIT
Group:		Development/Python
URL:		https://github.com/twilio/twilio-python/
Source0:	twilio-9.10.9.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Twilio API client and TwiML generator.

%prep
%setup -q -n twilio-9.10.9

%files
%license LICENSE
%doc README.md
%{python_sitelib}/twilio
%{python_sitelib}/twilio-%{version}-py%{pyver}.egg-info
