%global provider    google
Name:           leapp-rhui-%{provider}
Version:        1.0.1
Release:        1%{?dist}
Summary:        Leapp in-place upgrade cloud specific package

# Provider variable is name of subdirectory that is cloud specific, please
# refer to Leapp documentation/code for what subdir you should use.
# Examples: aws, azure, google
%global leappfilespath      %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%global leapp_gpg_path      %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel/rpm-gpg
%global old_leapp_gpg_path  %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rpm-gpg

%global debug_package %{nil}

License:        LGPLv2+
URL:            http://redhat.com
Source0:        %{name}-%{version}.tar.gz
BuildRoot:      %{_tmppath}/%{name}-%{version}

# Update description
%description
Leapp in-place upgrade on Google

# The SAP subpackage is built for x86_64 only (no aarch64 SAP content/certs).
%ifarch x86_64
%package sap
Summary: Leapp in-place upgrade cloud specific package (SAP)
Group:   System Environment/Base
Conflicts:      %{name}
%description sap
Leapp in-place upgrade of SAP on Google
%endif

%prep
%setup -q -n %{name}-%{version}

%build

%install
rm -rf $RPM_BUILD_ROOT

mkdir -p %{buildroot}%{leappfilespath}/%{provider}
# The SAP directory/subpackage exists on x86_64 only.
%ifarch x86_64
mkdir -p %{buildroot}%{leappfilespath}/%{provider}-sap
%endif

%if 0%{?rhel} == 7
# Base RHEL
cp src/7to8/base/leapp-%{provider}.repo %{buildroot}/%{leappfilespath}/%{provider}

# GPG
mkdir -p %{buildroot}%{leapp_gpg_path}/8
cp src/7to8/yum-key.gpg %{buildroot}/%{leapp_gpg_path}/8

# SAP Bundles (x86_64 only)
%ifarch x86_64
cp src/7to8/sap/leapp-%{provider}-sap.repo %{buildroot}%{leappfilespath}/%{provider}-sap
%endif
%endif

%if 0%{?rhel} == 8
cp src/8to9/base/leapp-%{provider}.repo  %{buildroot}/%{leappfilespath}/%{provider}

# SAP Bundles (x86_64 only)
%ifarch x86_64
cp src/8to9/sap/leapp-%{provider}-sap.repo %{buildroot}%{leappfilespath}/%{provider}-sap
%endif
%endif

%if 0%{?rhel} == 9
# GPG
mkdir -p %{buildroot}%{leapp_gpg_path}/10
mkdir -p %{buildroot}%{old_leapp_gpg_path}/10
cp src/9to10/rpm-package-key-v10.gpg %{buildroot}/%{leapp_gpg_path}/10
cp src/9to10/rpm-package-key-v10.gpg %{buildroot}/%{old_leapp_gpg_path}/10

mkdir -p %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/
mkdir -p %{buildroot}%{_sysconfdir}/leapp/files/

cp src/9to10/base/google-cloud.repo      %{buildroot}%{_sysconfdir}/leapp/files/leapp_upgrade_repositories.repo
cp src/9to10/base/rh-cloud.repo          %{buildroot}%{leappfilespath}/%{provider}
cp src/9to10/base/leapp-rhui-config.yaml %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/

cp src/9to10/sap/rh-cloud.repo           %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/leapp-rhui-config.yaml  %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config-sap.yaml

%ifarch x86_64

cp src/9to10/base/x86_64/ca.crt                 %{buildroot}%{leappfilespath}/%{provider}
cp src/9to10/base/x86_64/content.crt            %{buildroot}%{leappfilespath}/%{provider}
cp src/9to10/base/x86_64/key.pem                %{buildroot}%{leappfilespath}/%{provider}

# SAP bundles are shipped on x86_64 only
cp src/9to10/sap/rh-cloud.repo           %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/leapp-rhui-config.yaml  %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config-sap.yaml
cp src/9to10/sap/ca.crt                 %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/content.crt            %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/key.pem                %{buildroot}%{leappfilespath}/%{provider}-sap

%elifarch aarch64

cp src/9to10/base/aarch64/ca.crt                %{buildroot}%{leappfilespath}/%{provider}
cp src/9to10/base/aarch64/content.crt           %{buildroot}%{leappfilespath}/%{provider}
cp src/9to10/base/aarch64/key.pem               %{buildroot}%{leappfilespath}/%{provider}

cp src/9to10/sap/ca.crt                 %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/content.crt            %{buildroot}%{leappfilespath}/%{provider}-sap
cp src/9to10/sap/key.pem                %{buildroot}%{leappfilespath}/%{provider}-sap

sed -i 's/x86_64/aarch64/g' %{buildroot}%{leappfilespath}/%{provider}/rh-cloud.repo
sed -i 's/x86_64/aarch64/g' %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config.yaml
sed -i 's/x86_64/aarch64/g' %{buildroot}%{_sysconfdir}/leapp/files/leapp_upgrade_repositories.repo

sed -i 's/x86_64/aarch64/g' %{buildroot}%{leappfilespath}/%{provider}-sap/rh-cloud.repo
sed -i 's/x86_64/aarch64/g' %{buildroot}%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config-sap.yaml

%endif

%endif

exit 0

%if 0%{?rhel} == 7
%files
# List the directtories we have created so that uninstalling the package will clean them up
%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel/rpm-gpg
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel/rpm-gpg/8

/%{leappfilespath}/%{provider}/leapp-%{provider}.repo
/%{leapp_gpg_path}/8/yum-key.gpg

%ifarch x86_64
%files sap
# List the directtories we have created so that uninstalling the package will clean them up
%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}-sap
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel/rpm-gpg
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/distro/rhel/rpm-gpg/8

/%{leappfilespath}/%{provider}-sap/leapp-%{provider}-sap.repo
/%{leapp_gpg_path}/8/yum-key.gpg
%endif
%endif

%if 0%{?rhel} == 8

%files
# List the directtories we have created so that uninstalling the package will clean them up
%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}

/%{leappfilespath}/%{provider}/leapp-%{provider}.repo

%ifarch x86_64
%files sap
# List the directtories we have created so that uninstalling the package will clean them up
%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}-sap

/%{leappfilespath}/%{provider}-sap/leapp-%{provider}-sap.repo
%endif
%endif

%if 0%{?rhel} == 9

%files

%dir %{_sysconfdir}/leapp/actor_conf.d/

%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}

%dir /%{leapp_gpg_path}
%dir /%{leapp_gpg_path}/10

%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config.yaml
%{_sysconfdir}/leapp/files/leapp_upgrade_repositories.repo

%{leappfilespath}/%{provider}/ca.crt
%{leappfilespath}/%{provider}/content.crt
%{leappfilespath}/%{provider}/key.pem
%{leappfilespath}/%{provider}/rh-cloud.repo

/%{leapp_gpg_path}/10/rpm-package-key-v10.gpg
/%{old_leapp_gpg_path}/10/rpm-package-key-v10.gpg

%ifarch x86_64
%files sap
%dir %{_datadir}/leapp-repository
%dir %{_datadir}/leapp-repository/repositories
%dir %{_datadir}/leapp-repository/repositories/system_upgrade
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui
%dir %{_datadir}/leapp-repository/repositories/system_upgrade/common/files/rhui/%{provider}-sap
%{leappfilespath}/%{provider}-sap/ca.crt
%{leappfilespath}/%{provider}-sap/content.crt
%{leappfilespath}/%{provider}-sap/key.pem
%{leappfilespath}/%{provider}-sap/rh-cloud.repo
%{_sysconfdir}/leapp/files/leapp_upgrade_repositories.repo

%dir /%{leapp_gpg_path}
%dir /%{leapp_gpg_path}/10
/%{leapp_gpg_path}/10/rpm-package-key-v10.gpg
/%{old_leapp_gpg_path}/10/rpm-package-key-v10.gpg

%dir %{_sysconfdir}/leapp/actor_conf.d/
%{_sysconfdir}/leapp/actor_conf.d/leapp-rhui-config-sap.yaml

%endif
%endif

%changelog
* Wed Dec 02 2026 Karolina Kula <kkula@redhat.com> 1.0.1-1
- Add condition for SAP subpackage
- Fix paths for certificates

* Wed Mar 25 2026 Michal Hecko <mhecko@redhat.com> 1.0.0-8
- add RHEL 9 package for SAP images

* Fri Sep 26 2025 Michal Hecko <mhecko@redhat.com> 1.0.0-7
- add RHEL 9 package

* Tue May 14 2024 Michal Hecko <mhecko@redhat.com> 1.0.0-6
- drop dependencies on leapp and leapp-upgrade-el{X}to{X+1}

* Fri Mar 8 2024 Matej Matuska <mmatuska@redhat.com> 1.0.0-5
- Include RHUI client repository RPM GPG keys on el7

* Fri Jan 26 2024 Michal Hecko <mhecko@redhat.com> 1.0.0-4
- add dependencies on leapp to the leapp-rhui-*-sap packages

* Thu Aug 24 2023 Peter Mocary <pmocary@redhat.com> 1.0.0-3
- Do not include target RHUI keys and certs

* Wed Jul 19 2023 Peter Mocary <pmocary@redhat.com> 1.0.0-2
- Remove $basearch from repository IDs
