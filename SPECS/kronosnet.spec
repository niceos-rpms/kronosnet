# RU: Опции сборки (управляются через --with/--without).
# EN: Build options (controlled via --with/--without).
%bcond_without sctp
%bcond_without nss
%bcond_without openssl
%bcond_without zlib
%bcond_without lz4
%bcond_without lzo2
%bcond_without lzma
%bcond_without bzip2
%bcond_without zstd
%bcond_without libnozzle
%bcond_with    buildman
%bcond_without installtests
%bcond_with    runautogen
%bcond_with    check

Name:           kronosnet
Version:        1.32
Release:        1%{?dist}

Summary:        Multipoint-to-multipoint VPN daemon
Summary(ru):    Демон multipoint VPN для кластера

License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://kronosnet.org
Source0:        https://kronosnet.org/releases/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  libqb-devel
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

%if %{with buildman}
BuildRequires:  doxygen
BuildRequires:  doxygen2man
BuildRequires:  libxml2-devel
%endif

%if %{with sctp}
BuildRequires:  lksctp-tools-devel
%endif

%if %{with nss}
BuildRequires:  nss-devel
%endif

%if %{with openssl}
BuildRequires:  openssl-devel
%endif

%if %{with zlib}
BuildRequires:  zlib-devel
%endif

%if %{with lz4}
BuildRequires:  lz4-devel
%endif

%if %{with lzo2}
BuildRequires:  lzo-devel
%endif

%if %{with lzma}
BuildRequires:  xz-devel
%endif

%if %{with bzip2}
BuildRequires:  bzip2-devel
%endif

%if %{with zstd}
BuildRequires:  zstd-devel
%endif

%if %{with libnozzle}
BuildRequires:  libnl3-devel
%endif

%if %{with runautogen}
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
%endif

%description
Kronosnet (knet) provides a multipoint-to-multipoint transport layer designed for
high-availability cluster communication. It includes core switching libraries
and optional crypto/compression plugins used to build resilient cluster network
stacks.

%description -l ru
Kronosnet (knet) предоставляет multipoint-to-multipoint транспортный слой для
высокодоступных кластеров. Пакет включает базовые библиотеки коммутации и
опциональные плагины криптографии/сжатия, используемые для построения устойчивой
кластерной сети.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
Development headers and libraries for building applications with %{name}.

%description -l ru -n %{name}-devel
Заголовочные файлы и библиотеки для разработки приложений с использованием %{name}.

%if %{with buildman}
%package -n doxygen2man
Summary:        Man page generator from Doxygen XML
Summary(ru):    Генератор man-страниц из Doxygen XML
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n doxygen2man
Program to generate nicely formatted man pages from Doxygen XML files.

%description -l ru -n doxygen2man
Утилита для генерации корректно оформленных man-страниц из XML-файлов Doxygen.
%endif

%package -n libknet1
Summary:        Kronosnet core switching library
Summary(ru):    Библиотека коммутации kronosnet
License:        LGPL-2.1-or-later

%description -n libknet1
The core kronosnet switching implementation provided as a shared library.

%description -l ru -n libknet1
Основная реализация коммутации kronosnet в виде разделяемой библиотеки.

%package -n libknet1-devel
Summary:        Development files for libknet1
Summary(ru):    Файлы разработки libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n libknet1-devel
Headers and pkg-config metadata for developing with libknet1.

%description -l ru -n libknet1-devel
Заголовочные файлы и pkg-config метаданные для разработки с libknet1.

%if %{with libnozzle}
%package -n libnozzle1
Summary:        TAP device pool management library
Summary(ru):    Библиотека управления TAP-устройствами
License:        LGPL-2.1-or-later

%description -n libnozzle1
Library to manage a pool of TAP devices and related helper infrastructure.

%description -l ru -n libnozzle1
Библиотека для управления пулом TAP-устройств и связанной инфраструктурой.

%package -n libnozzle1-devel
Summary:        Development files for libnozzle1
Summary(ru):    Файлы разработки libnozzle1
License:        LGPL-2.1-or-later
Requires:       libnozzle1%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n libnozzle1-devel
Headers and pkg-config metadata for developing with libnozzle1.

%description -l ru -n libnozzle1-devel
Заголовочные файлы и pkg-config метаданные для разработки с libnozzle1.
%endif

%if %{with nss}
%package -n libknet1-crypto-nss-plugin
Summary:        NSS crypto plugin for libknet1
Summary(ru):    NSS крипто-плагин для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-crypto-nss-plugin
Provides NSS crypto support for libknet1.

%description -l ru -n libknet1-crypto-nss-plugin
Плагин, добавляющий поддержку NSS-криптографии для libknet1.
%endif

%if %{with openssl}
%package -n libknet1-crypto-openssl-plugin
Summary:        OpenSSL crypto plugin for libknet1
Summary(ru):    OpenSSL крипто-плагин для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-crypto-openssl-plugin
Provides OpenSSL crypto support for libknet1.

%description -l ru -n libknet1-crypto-openssl-plugin
Плагин, добавляющий поддержку OpenSSL-криптографии для libknet1.
%endif

%if %{with zlib}
%package -n libknet1-compress-zlib-plugin
Summary:        zlib compression plugin for libknet1
Summary(ru):    Плагин сжатия zlib для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-zlib-plugin
Provides zlib compression support for libknet1.

%description -l ru -n libknet1-compress-zlib-plugin
Плагин, добавляющий поддержку сжатия zlib для libknet1.
%endif

%if %{with lz4}
%package -n libknet1-compress-lz4-plugin
Summary:        lz4 compression plugins for libknet1
Summary(ru):    Плагины сжатия lz4 для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-lz4-plugin
Provides lz4 and lz4hc compression support for libknet1.

%description -l ru -n libknet1-compress-lz4-plugin
Плагины, добавляющие поддержку сжатия lz4 и lz4hc для libknet1.
%endif

%if %{with lzo2}
%package -n libknet1-compress-lzo2-plugin
Summary:        lzo2 compression plugin for libknet1
Summary(ru):    Плагин сжатия lzo2 для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-lzo2-plugin
Provides lzo2 compression support for libknet1.

%description -l ru -n libknet1-compress-lzo2-plugin
Плагин, добавляющий поддержку сжатия lzo2 для libknet1.
%endif

%if %{with lzma}
%package -n libknet1-compress-lzma-plugin
Summary:        lzma compression plugin for libknet1
Summary(ru):    Плагин сжатия lzma для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-lzma-plugin
Provides lzma compression support for libknet1.

%description -l ru -n libknet1-compress-lzma-plugin
Плагин, добавляющий поддержку сжатия lzma для libknet1.
%endif

%if %{with bzip2}
%package -n libknet1-compress-bzip2-plugin
Summary:        bzip2 compression plugin for libknet1
Summary(ru):    Плагин сжатия bzip2 для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-bzip2-plugin
Provides bzip2 compression support for libknet1.

%description -l ru -n libknet1-compress-bzip2-plugin
Плагин, добавляющий поддержку сжатия bzip2 для libknet1.
%endif

%if %{with zstd}
%package -n libknet1-compress-zstd-plugin
Summary:        zstd compression plugin for libknet1
Summary(ru):    Плагин сжатия zstd для libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}

%description -n libknet1-compress-zstd-plugin
Provides zstd compression support for libknet1.

%description -l ru -n libknet1-compress-zstd-plugin
Плагин, добавляющий поддержку сжатия zstd для libknet1.
%endif

%package -n libknet1-crypto-plugins-all
Summary:        Meta package for libknet1 crypto plugins
Summary(ru):    Метапакет крипто-плагинов libknet1
License:        LGPL-2.1-or-later
%if %{with nss}
Requires:       libknet1-crypto-nss-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with openssl}
Requires:       libknet1-crypto-openssl-plugin%{?_isa} = %{version}-%{release}
%endif

%description -n libknet1-crypto-plugins-all
Meta package to install all enabled libknet1 crypto plugins.

%description -l ru -n libknet1-crypto-plugins-all
Метапакет для установки всех включённых крипто-плагинов libknet1.

%package -n libknet1-compress-plugins-all
Summary:        Meta package for libknet1 compression plugins
Summary(ru):    Метапакет плагинов сжатия libknet1
License:        LGPL-2.1-or-later
%if %{with zlib}
Requires:       libknet1-compress-zlib-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with lz4}
Requires:       libknet1-compress-lz4-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with lzo2}
Requires:       libknet1-compress-lzo2-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with lzma}
Requires:       libknet1-compress-lzma-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with bzip2}
Requires:       libknet1-compress-bzip2-plugin%{?_isa} = %{version}-%{release}
%endif
%if %{with zstd}
Requires:       libknet1-compress-zstd-plugin%{?_isa} = %{version}-%{release}
%endif

%description -n libknet1-compress-plugins-all
Meta package to install all enabled libknet1 compression plugins.

%description -l ru -n libknet1-compress-plugins-all
Метапакет для установки всех включённых плагинов сжатия libknet1.

%package -n libknet1-plugins-all
Summary:        Meta package for all libknet1 plugins
Summary(ru):    Метапакет всех плагинов libknet1
License:        LGPL-2.1-or-later
Requires:       libknet1-compress-plugins-all%{?_isa} = %{version}-%{release}
Requires:       libknet1-crypto-plugins-all%{?_isa} = %{version}-%{release}

%description -n libknet1-plugins-all
Meta package to install all enabled libknet1 plugins.

%description -l ru -n libknet1-plugins-all
Метапакет для установки всех включённых плагинов libknet1.

%if %{with installtests}
%package -n kronosnet-tests
Summary:        Kronosnet test suite
Summary(ru):    Набор тестов kronosnet
License:        GPL-2.0-or-later
Requires:       libknet1%{?_isa} = %{version}-%{release}
%if %{with libnozzle}
Requires:       libnozzle1%{?_isa} = %{version}-%{release}
%endif

%description -n kronosnet-tests
This package contains the libknet (and optionally libnozzle) test suite.

%description -l ru -n kronosnet-tests
Пакет содержит набор тестов libknet (и, опционально, libnozzle).
%endif

%prep
%autosetup -n %{name}-%{version}

%build
%if %{with runautogen}
./autogen.sh
%endif

%configure \
%if %{with installtests}
    --enable-install-tests \
%else
    --disable-install-tests \
%endif
%if %{with buildman}
    --enable-man \
%else
    --disable-man \
%endif
%if %{with sctp}
    --enable-libknet-sctp \
%else
    --disable-libknet-sctp \
%endif
%if %{with nss}
    --enable-crypto-nss \
%else
    --disable-crypto-nss \
%endif
%if %{with openssl}
    --enable-crypto-openssl \
%else
    --disable-crypto-openssl \
%endif
%if %{with zlib}
    --enable-compress-zlib \
%else
    --disable-compress-zlib \
%endif
%if %{with lz4}
    --enable-compress-lz4 \
%else
    --disable-compress-lz4 \
%endif
%if %{with lzo2}
    --enable-compress-lzo2 \
%else
    --disable-compress-lzo2 \
%endif
%if %{with lzma}
    --enable-compress-lzma \
%else
    --disable-compress-lzma \
%endif
%if %{with bzip2}
    --enable-compress-bzip2 \
%else
    --disable-compress-bzip2 \
%endif
%if %{with zstd}
    --enable-compress-zstd \
%else
    --disable-compress-zstd \
%endif
%if %{with libnozzle}
    --enable-libnozzle \
%else
    --disable-libnozzle \
%endif
    --with-initdefaultdir=%{_sysconfdir}/sysconfig/ \
    --with-systemddir=%{_unitdir}

%make_build

%check
%if %{with check}
%make_build check
%endif

%install
%make_install

# tree cleanup
# remove static libraries
find %{buildroot} -name "*.a" -exec rm {} \;
# remove libtools leftovers
find %{buildroot} -name "*.la" -exec rm {} \;

rm -rf %{buildroot}/usr/share/doc/kronosnet

%files
%license COPYING.* COPYRIGHT
# %{_sbindir}/kronosnetd
# %{_sbindir}/knet-keygen
# %{_unitdir}/kronosnetd.service
# %{_sysconfdir}/sysconfig/kronosnetd

%files devel
%license COPYING.* COPYRIGHT

%files -n libknet1
%license COPYING.* COPYRIGHT
%{_libdir}/libknet.so.*
%dir %{_libdir}/kronosnet

%post -n libknet1 -p /sbin/ldconfig
%postun -n libknet1 -p /sbin/ldconfig

%files -n libknet1-devel
%license COPYING.* COPYRIGHT
%{_includedir}/libknet.h
%{_libdir}/libknet.so
%{_libdir}/pkgconfig/libknet.pc
%if %{with buildman}
%{_mandir}/man3/knet*.3*
%endif

%if %{with libnozzle}
%files -n libnozzle1
%license COPYING.* COPYRIGHT
%{_libdir}/libnozzle.so.*

%post -n libnozzle1 -p /sbin/ldconfig
%postun -n libnozzle1 -p /sbin/ldconfig

%files -n libnozzle1-devel
%license COPYING.* COPYRIGHT
%{_includedir}/libnozzle.h
%{_libdir}/libnozzle.so
%{_libdir}/pkgconfig/libnozzle.pc
%if %{with buildman}
%{_mandir}/man3/nozzle*.3*
%endif
%endif

%if %{with nss}
%files -n libknet1-crypto-nss-plugin
%{_libdir}/kronosnet/crypto_nss.so
%endif

%if %{with openssl}
%files -n libknet1-crypto-openssl-plugin
%{_libdir}/kronosnet/crypto_openssl.so
%endif

%if %{with zlib}
%files -n libknet1-compress-zlib-plugin
%{_libdir}/kronosnet/compress_zlib.so
%endif

%if %{with lz4}
%files -n libknet1-compress-lz4-plugin
%{_libdir}/kronosnet/compress_lz4.so
%{_libdir}/kronosnet/compress_lz4hc.so
%endif

%if %{with lzo2}
%files -n libknet1-compress-lzo2-plugin
%{_libdir}/kronosnet/compress_lzo2.so
%endif

%if %{with lzma}
%files -n libknet1-compress-lzma-plugin
%{_libdir}/kronosnet/compress_lzma.so
%endif

%if %{with bzip2}
%files -n libknet1-compress-bzip2-plugin
%{_libdir}/kronosnet/compress_bzip2.so
%endif

%if %{with zstd}
%files -n libknet1-compress-zstd-plugin
%{_libdir}/kronosnet/compress_zstd.so
%endif

%files -n libknet1-crypto-plugins-all

%files -n libknet1-compress-plugins-all

%files -n libknet1-plugins-all

%if %{with installtests}
%files -n kronosnet-tests
%{_libdir}/kronosnet/tests/*
%endif

%if %{with buildman}
%files -n doxygen2man
%{_bindir}/doxygen2man
%{_mandir}/man1/doxygen2man.1*
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.32-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
