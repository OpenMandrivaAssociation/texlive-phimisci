%global tl_name phimisci
%global tl_revision 78451

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.4
Release:	%{tl_revision}.1
Summary:	A document class for the journal Philosophy and the Mind Sciences
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/phimisci
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/phimisci.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/phimisci.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/phimisci.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a document class for the open-access journal
Philosophy and the Mind Sciences.

