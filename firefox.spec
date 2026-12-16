# Bloatzilla's build system _sucks_
%undefine _debugsource_packages

#
# WARNING, READ FIRST:
#
# This is a special package that needs special treatment. Due to the amount of
# security updates it needs, it's common to ship new upstream versions instead of patching.
# That means this package MUST be BUILDABLE for stable official releases.
# This also means only STABLE upstream releases, NO betas.
# This is a discussed topic. Please, do not flame it again.

# Set up Google API keys, see http://www.chromium.org/developers/how-tos/api-keys
# OpenMandriva key, id and secret
# For your own builds, please get your own set of keys.
%define google_api_key AIzaSyAraWnKIFrlXznuwvd3gI-gqTozL-H-8MU
%define google_default_client_id 1089316189405-m0ropn3qa4p1phesfvi2urs7qps1d79o.apps.googleusercontent.com
%define google_default_client_secret RDdr-pHq2gStY4uw0m-zxXeo
%define mozilla_api_key 9008bb7e-1e22-4038-94fe-047dd48ccc0b

%define firefox_appid \{ec8030f7-c20a-464f-9b0e-13a3a9e97384\}
%define firefox_langdir %{_datadir}/mozilla/extensions/%{firefox_appid}
%define mozillalibdir %{_libdir}/%{name}-%{version}
%define pluginsdir %{_libdir}/mozilla/plugins

# libxul.so is provided by libxulrunnner2.0.
%global __requires_exclude libxul.so

# The totally messed up build system insists on *.o files being ELF
# (and not LLVM bytecode)
%define _disable_lto 1

# use bundled cbindgen
# currently enabled as updating all rust deps would take eons
# as of Firefox 160 and Rust 1.100, vendoring cbindgen changes and require now sync.
# please use vendoring script from Fedora: gen_cbindgen-vendor.sh
# or manually run cargo vendor but after it run additional synchronization step included in this script
%global use_bundled_cbindgen  0

# Optional Qt 6 build. The default (GTK) build is always done; enabling Qt
# results in a WebKitGTK-style double build producing a separate firefox-qt
# package with its own tree (toolkit is compiled into libxul):
#   rpmbuild -bb --with qt ...
#   abb build --define=_with_qt=1
%bcond_with qt

%if %{with qt}
# Qt build installs to a separate tree, the default (GTK) build keeps
# the original %%{mozillalibdir} path.
%define mozillalibdir_qt %{_libdir}/%{name}-qt-%{version}
%endif

%bcond_with valgrind

# pgo seems to cause segfault on znver1
%ifarch znver1
%bcond_with pgo
%else
%bcond_without pgo
%endif

%define build_py python3

# enable use system python modules
# currently broken
%bcond_with system_python

# this seems fragile, so require the exact version or later (#58754)
%define nss_version %(pkg-config --modversion nss &>/dev/null && pkg-config --modversion nss 2>/dev/null || echo 0)
%define nspr_version %(pkg-config --modversion nspr &>/dev/null && pkg-config --modversion nspr 2>/dev/null |sed -e 's!\.0!!' || echo 0)

%define update_channel release

%define xpidir https://ftp.mozilla.org/pub/firefox/releases/%{version}%{?beta:%{beta}}/linux-x86_64/xpi/

# Supported l10n language lists
%define langlist af ar ast be bg bn br bs ca cs cy da de el en_GB eo es_AR es_CL es_ES es_MX et eu fa fi fr fy ga_IE gd gl gu_IN he hi hr hu hy id is it ja kk ko km kn lt lv mk mr nb_NO nl nn_NO pa_IN pl pt_BR pt_PT ro ru si sk sl sq sr sv_SE ta te th tr uk vi zh_CN zh_TW

# Disabled l10n languages, for any reason
# - no locales-XX package:
# uu ak rm son

# Disabled hunspell dicts, for any reason (e.g. because there is no dictionary for the language)
%define disabled_dict_langlist as ast bs bn_BD bn_IN br es_AR es_CL fi gu_IN ja kk kn ko lg mai mk ml pa_IN ta_LK si sq sr te tr zh_CN zh_TW

# Language descriptions
%define language_ak ak
%define langname_ak Akan
%define language_ar ar
%define langname_ar Arabic
%define language_ast ast
%define langname_ast Asturian
%define language_af af
%define langname_af Afrikaans
%define language_be be
%define langname_be Belarusian
%define language_bg bg
%define langname_bg Bulgarian
%define language_bn bn
%define langname_bn Bengali
%define language_br br
%define langname_br Breton
%define language_bs bs
%define langname_bs Bosnian
%define language_ca ca
%define langname_ca Catalan
%define language_cs cs
%define langname_cs Czech
%define language_cy cy
%define langname_cy Welsh
%define language_da da
%define langname_da Dansk
%define language_de de
%define langname_de German
%define language_el el
%define langname_el Greek
%define language_en_GB en-GB
%define langname_en_GB British English
%define language_eo eo
%define langname_eo Esperanto
%define language_es_AR es-AR
%define langname_es_AR Spanish (Argentina)
%define language_es_CL es-CL
%define langname_es_CL Spanish (Chile)
%define language_es_ES es-ES
%define langname_es_ES Spanish
%define language_es_MX es-MX
%define langname_es_MX Spanish (Mexico)
%define language_et et
%define langname_et Estonian
%define language_eu eu
%define langname_eu Basque
%define language_fa fa
%define langname_fa Farsi
%define language_fi fi
%define langname_fi Finnish
%define language_fr fr
%define langname_fr French
%define language_fy fy-NL
%define langname_fy Frisian
%define language_ga_IE ga-IE
%define langname_ga_IE Irish
%define language_gd gd
%define langname_gd Scottish Gaelic
%define language_gl gl
%define langname_gl Galician
%define language_gu_IN gu-IN
%define langname_gu_IN Gujarati
%define language_he he
%define langname_he Hebrew
%define language_hi hi-IN
%define langname_hi Hindi
%define language_hr hr
%define langname_hr Croatian
%define language_hu hu
%define langname_hu Hungarian
%define language_hy hy-AM
%define langname_hy Armenian
%define language_id id
%define langname_id Indonesian
%define language_is is
%define langname_is Icelandic
%define language_it it
%define langname_it Italian
%define language_ja ja
%define langname_ja Japanese
%define language_kk kk
%define langname_kk Kazakh
%define language_ko ko
%define langname_ko Korean
%define language_km km
%define langname_km Khmer
%define language_kn kn
%define langname_kn Kannada
%define language_ku ku
%define langname_ku Kurdish
%define language_lg lg
%define langname_lg Ganda
%define language_lt lt
%define langname_lt Lithuanian
%define language_lv lv
%define langname_lv Latvian
%define language_mk mk
%define langname_mk Macedonian
%define language_mr mr
%define langname_mr Marathi
%define language_nb_NO nb-NO
%define langname_nb_NO Norwegian Bokmaal
%define language_nn_NO nn-NO
%define langname_nn_NO Norwegian Nynorsk
%define language_nl nl
%define langname_nl Dutch
%define language_nso nso
%define langname_nso Northern Sotho
%define language_pa_IN pa-IN
%define langname_pa_IN Punjabi (gurmukhi)
%define language_pl pl
%define langname_pl Polish
%define language_pt_BR pt-BR
%define langname_pt_BR Brazilian portuguese
%define language_pt_PT pt-PT
%define langname_pt_PT Portuguese
%define language_rm rm
%define langname_rm Rumantsch
%define language_ro ro
%define langname_ro Romanian
%define language_ru ru
%define langname_ru Russian
%define language_si si
%define langname_si Sinhala
%define language_sk sk
%define langname_sk Slovak
%define language_sl sl
%define langname_sl Slovenian
%define language_son son
%define langname_son So?ay
%define language_sq sq
%define langname_sq Shqipe
%define language_sr sr
%define langname_sr Serbian
%define language_sv_SE sv-SE
%define langname_sv_SE Swedish
%define language_ta ta
%define langname_ta Tamil
%define language_ta_LK ta-LK
%define langname_ta_LK Tamil (Sri Lanka)
%define language_te te
%define langname_te Telugu
%define language_th th
%define langname_th Thai
%define language_tr tr
%define langname_tr Turkish
%define language_uk uk
%define langname_uk Ukrainian
%define language_uk_UA uk-UA
%define langname_uk_UA Ukrainian
%define language_vi vi
%define langname_vi Vietnamese
%define language_zh_CN zh-CN
%define langname_zh_CN Simplified Chinese
%define language_zh_TW zh-TW
%define langname_zh_TW Traditional Chinese
%define language_zu zu
%define langname_zu Zulu

# Defaults (all languages enabled by default)
# dicts
%{expand:%(for lang in %{langlist}; do if echo " %{disabled_dict_langlist} " |grep -q " $lang "; then echo "%%define with_dict_$lang 0"; else echo "%%define with_dict_$lang 1"; fi; done)}

# Locales
%{expand:%(for lang in %{langlist}; do echo "%%global locale_$lang $(echo $lang | cut -d _ -f 1) "; done)}

#define beta b9

Summary:	Next generation web browser
Name:		firefox
# IMPORTANT: When updating, you MUST also update the l10n files by running
# download.sh after editing the version number
Version:	162.0
Release:	%{?beta:0.%{beta}.}3
License:	MPLv1+
Group:		Networking/WWW
Url:		https://www.mozilla.com/firefox/
Source0:	http://ftp.mozilla.org/pub/%{name}/releases/%{version}%{?beta:%{beta}}/source/%{name}-%{version}%{?beta:%{beta}}.source.tar.xz
%if 0%{?use_bundled_cbindgen}
Source2:	cbindgen-vendor.tar.xz
%endif
Source4:	%{name}.desktop
Source5:	firefox-searchengines-jamendo.xml
Source6:	firefox-searchengines-exalead.xml
Source8:	firefox-searchengines-askcom.xml
Source9:	kde.js
Source10:	firefox-searchengines-yandex.xml
Source12:	firefox-omv-default-prefs.js
Source13:	firefox-l10n-template.in
Source21:	distribution.ini
Source100:      firefox.rpmlintrc
Source101:	https://src.fedoraproject.org/rpms/firefox/blob/rawhide/f/gen_cbindgen-vendor.sh
# l10n sources
%{expand:%(\
        i=500; \
        for lang in %langlist; do\
                echo "%%{expand:Source$i: %{xpidir}%%{language_$lang}.xpi}";\
                i=$[i+1];\
        done\
        )
}

Patch15:	build-arm-libopus.patch
Patch16:	firefox-103.0-glibc-2.36.patch
Patch17:	firefox-112.0.1-no-static-libstdc++.patch

Patch51:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/0001-GLIBCXX-fix-for-GCC-12.patch
#Patch52:	0003-Patch-glsl-optimizer-to-build-with-glibc-2.43.patch
Patch61:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/mozilla-1196777.patch
Patch62:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/mozilla-1516803.patch
# GetSystemProxyDirect is already upstream in 153+
#Patch63:	mozilla-2040125.patch

# Restore --with-system-harfbuzz (removed upstream; always vendor otherwise).
# Disabled for now: system lib + -fvisibility=hidden produces
# "undefined hidden symbol: hb_*" at libxul link time. Revisit later.
#Patch70:	firefox-system-harfbuzz.patch

# In-tree HarfBuzz: Clang 23 promotes -Wunused-template via -Wunused error pragma
Patch71:	firefox-harfbuzz-clang-unused-template.patch

# System NSS 3.134 mozpkix headers must not shadow the in-tree mozpkix
# Firefox actually links. Otherwise TrustDomain is abstract (ML-DSA virtuals).
Patch72:	firefox-system-nss-mozpkix-include-order.patch

%if %{with qt}
# Qt support
Patch100:	0001-Bug-2054387-Build-system-add-cairo-qt-toolkit-option.patch
Patch101:	0002-Bug-2054387-widget-qt-add-exclusive-Qt-6-widget-back.patch
Patch102:	0003-Bug-2054387-IPC-wire-Chromium-message-pump-for-Qt.-r.patch
Patch103:	0004-Bug-2054387-gfx-Qt-platform-GL-EGL-and-WebRender-int.patch
Patch104:	0005-Bug-2054387-widget-gtk-share-DMABuf-helpers-with-Qt-.patch
Patch105:	0006-Bug-2054387-a11y-add-Qt-accessibility-backend.-r-acc.patch
Patch106:	0007-Bug-2054387-browser-Qt-shell-service-and-preferences.patch
Patch107:	0008-Bug-2054387-media-enable-VAAPI-DMABuf-and-WebRTC-pat.patch
Patch108:	0009-Bug-2054387-toolkit-FreeDesktop-services-and-portals.patch
Patch109:	0010-Bug-2054387-sandbox-and-misc-Qt-support-cleanups.-r-.patch
# Wire real fontconfig/Qt font options (AA, hinting, subpixel); 0004 left stubs.
Patch110:	0011-Bug-2054387-Qt-font-options-from-fontconfig.patch
# Fractional DPR: keep stable device size so pages do not 1px-shake on reflow.
Patch111:	0012-Bug-2054387-Qt-stabilize-DPR-size-round-trip.patch
# Overlay scrollbars: avoid layout shift when ads cross overflow threshold.
Patch112:	0013-Bug-2054387-Qt-force-overlay-scrollbars.patch
# Wayland HiDPI: re-read devicePixelRatio after map; notify Gecko on scale change.
Patch113:	0014-Bug-2054387-Qt-handle-devicePixelRatio-scale-changes.patch
# Content sandbox: writable user fontconfig cache (fixes "No writable cache dirs").
Patch114:	0015-Bug-2054387-sandbox-writable-user-fontconfig-cache.patch
# Wayland activation reclaim series (shared with Thunderbird toolkit patches;
# numbering matches TB 0017–0024 — skip 0016 which is TB-only mail shell).
Patch115:	0017-Bug-2054387-Qt-keep-chrome-active-with-nofocus-popups.patch
Patch116:	0018-Bug-2054387-Qt-reclaim-activation-after-nofocus-popups.patch
Patch117:	0019-Bug-2054387-Qt-reclaim-after-dialog-idle-activation.patch
Patch118:	0020-Bug-2054387-Qt-stop-activation-reclaim-input-thrash.patch
Patch119:	0021-Bug-2054387-Qt-never-reclaim-activation-from-focus-handlers.patch
Patch120:	0022-Bug-2054387-Qt-clear-WindowTransparentForInput-on-Enable.patch
Patch121:	0023-Bug-2054387-Qt-safe-stacking-reclaim-without-focus-loops.patch
# Modal/dialog present, secondary top-level SW present, theme/tooltip paint,
# geometry deadband, mouse button state (from TB in-tree validation).
Patch122:	0024-Bug-2054387-Qt-modal-compose-theme-and-geometry-stabilization.patch
%endif

BuildRequires:	doxygen
BuildRequires:	gnutar
BuildRequires:	makedepend
BuildRequires:	make
BuildRequires:	glibc-static-devel
BuildRequires:	pkgconfig(python3)
%if %{with system_python}
BuildRequires:	python%{pyver}dist(aiohttp)
BuildRequires:	python%{pyver}dist(attrs)
BuildRequires:	python%{pyver}dist(argparse)
BuildRequires:	python%{pyver}dist(traceback2)
BuildRequires:	python%{pyver}dist(certifi)
BuildRequires:	python%{pyver}dist(cffi)
BuildRequires:	python%{pyver}dist(chardet)
BuildRequires:	python%{pyver}dist(colorama)
BuildRequires:	python%{pyver}dist(distro)
BuildRequires:	python%{pyver}dist(idna)
BuildRequires:	python%{pyver}dist(jsonschema)
BuildRequires:	python%{pyver}dist(multidict)
BuildRequires:	python%{pyver}dist(packaging)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(ply)
BuildRequires:	python%{pyver}dist(pyparsing)
BuildRequires:	python%{pyver}dist(pyrsistent)
BuildRequires:	python%{pyver}dist(requests)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(six)
BuildRequires:	python%{pyver}dist(urllib3)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(yarl)
BuildRequires:	python%{pyver}dist(zipp)
%endif
BuildRequires:	python%{pyver}dist(pyyaml)
BuildRequires:	rootcerts >= 1:20110830.00
BuildRequires:	unzip
BuildRequires:	wget
BuildRequires:	zip
BuildRequires:	pkgconfig(bzip2)
BuildRequires:	pkgconfig(libjpeg)
# Only needed if/when --with-system-harfbuzz is re-enabled (Patch70).
#BuildRequires:	pkgconfig(harfbuzz)
#BuildRequires:	pkgconfig(harfbuzz-subset)
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(dbus-glib-1)
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(libdrm)
BuildRequires:	pkgconfig(gbm)
BuildRequires:	pkgconfig(libpipewire-0.3)
BuildRequires:	pkgconfig(libspa-0.2)
BuildRequires:	pkgconfig(gtk+-3.0)
BuildRequires:	pkgconfig(hunspell)
BuildRequires:	pkgconfig(libffi)
BuildRequires:	pkgconfig(libIDL-2.0)
BuildRequires:	pkgconfig(libnotify)
BuildRequires:	pkgconfig(libpng) >= 1.6.34
BuildRequires:	pkgconfig(libproxy-1.0)
BuildRequires:	pkgconfig(libpulse)
BuildRequires:	pkgconfig(libstartup-notification-1.0)
BuildRequires:	pkgconfig(nspr) >= 4.32.0
BuildRequires:	pkgconfig(nss) >= 3.134
BuildRequires:	pkgconfig(libevent)
BuildRequires:	pkgconfig(icu-uc) >= 78.1
BuildRequires:	pkgconfig(icu-i18n) >= 78.1
BuildRequires:	pkgconfig(libwebp) >= 1.0.2
BuildRequires:	pkgconfig(libwebpdemux) >= 1.0.2
BuildRequires:	pkgconfig(aom) >= 3.0.0
BuildRequires:	pkgconfig(dav1d) >= 1.2.1
BuildRequires:	pkgconfig(ogg)
BuildRequires:	pkgconfig(opus)
BuildRequires:	pkgconfig(libpulse)
BuildRequires:	pkgconfig(theoradec)
BuildRequires:	pkgconfig(vorbis)
BuildRequires:	pkgconfig(vpx)
BuildRequires:	pkgconfig(xinerama)
BuildRequires:	pkgconfig(xscrnsaver)
BuildRequires:	pkgconfig(xt)
BuildRequires:	pkgconfig(zlib)
BuildRequires:  wasi-libc
BuildRequires:  wasi-libcxx
%if %{with qt}
BuildRequires:	pkgconfig(Qt6Core)
BuildRequires:	pkgconfig(Qt6DBus)
BuildRequires:	pkgconfig(Qt6Gui)
BuildRequires:	pkgconfig(Qt6Widgets)
BuildRequires:	pkgconfig(Qt6OpenGL)
BuildRequires:	pkgconfig(Qt6PrintSupport)
# System cairo for gfxFcPlatformFontList desktop font options (tree cairo is separate).
BuildRequires:	pkgconfig(cairo)
%endif
%if !0%{?use_bundled_cbindgen}
BuildRequires:	cbindgen >= 0.29.4
%endif
BuildRequires:	nss-static-devel
BuildRequires:	clang-devel
BuildRequires:	llvm-devel
BuildRequires:	stdc++-static-devel
%ifnarch %mips
%if %{with valgrind}
BuildRequires:	valgrind
BuildRequires:	pkgconfig(valgrind)
%endif
BuildRequires:	yasm >= 1.0.1
BuildRequires:	nasm
%endif
BuildRequires:	rust >= 1.66.0
BuildRequires:	cargo >= 1.66.0
BuildRequires:	nodejs >= 12.22.12
BuildRequires:	pkgconfig(jemalloc)
%if %{with pgo}
BuildRequires:	x11-server-xvfb
%endif
Requires:	indexhtml
# fixes bug #42096
Requires:	mailcap
Requires:	xdg-utils
Suggests:	%{_lib}canberra0
Suggests:	%{_lib}cups2

Provides:	mozilla-firefox = %{EVRD}
Provides:	webclient

Obsoletes:	firefox-ext-weave-sync
Obsoletes:	firefox-beta < 11
Obsoletes:	%{name}-gtk < %{EVRD}
# (tpg) needed for bookmarks
Requires(post):	distro-release-desktop
# (tpg) fix bug https://issues.openmandriva.org/show_bug.cgi?id=1525
Requires:	gtk3-modules

%description
The award-winning Web browser is now faster, more secure, and fully
customizable to your online life. With Firefox(R), we've added powerful new
features that make your online experience even better. It is an 'open source'
product which is  freely available, and is acquiring a growing proportion of
international web browser usage.

Firefox claims to offer a more secure web browsing experience than other
products, with better protection against spyware and other Internet-based
security threats.  It includes all the standard features of a modern web
browser, like Internet searching, tracking recently visited sites, setting up
shortcuts to favourite sites, customising the software behaviour and so on.
Firefox also includes  features like 'tabbed browsing' (opening several web
sites as sections within the same window) and methods for controlling pop-up
windows, cookies and downloaded files.

%if %{with qt}
%package qt
Summary:	Firefox built with the Qt 6 toolkit
Group:		Networking/WWW
Requires:	indexhtml
Requires:	mailcap
Requires:	xdg-utils
Requires(post):	distro-release-desktop
Suggests:	%{_lib}canberra0
Suggests:	%{_lib}cups2

%description qt
Firefox web browser built against the Qt 6 toolkit (cairo-qt).
This is an alternative build to the default GTK based firefox package,
installed to its own tree and started with /usr/bin/firefox-qt.
%endif

%package devel
Summary:	Development files for %{name}
Group:		Development/Other
Obsoletes:	firefox-beta-devel < 11

%description devel
Files and macros mainly for building Firefox extensions.

# Expand all languages packages.
%{expand:%(\
        for lang in %langlist; do\
                echo "%%{expand:%%(sed -e "s!__LANG__!$lang!g" %{SOURCE13} 2> /dev/null)}";\
        done\
        )
}

%prep
%autosetup -p1
# Needed as of Firefox 156 and Rust 1.98.1, because build fail with:
# checking for rust host triplet...
# ERROR: Don't know how to translate x86_64-openmandriva-linux-gnu for rustc
# *** Fix above errors and then restart with "./mach build"
# worth to replace sed by patch.
sed -i 's/vendor == "pc"/vendor in ("pc", "openmandriva")/' \
    build/moz.configure/rust.configure
%if 0
# NOT YET, needs more work
# Drop the gazillion of internalized ffmpeg copies,
# we want system ffmpeg
rm -rf media/ffvpx/libav{codec,util} dom/media/platforms/ffmpeg/ffmpeg* dom/media/platforms/ffmpeg/libav*
%endif

# We trust our toolchain. More than we trust hardcodes copied from
# whatever someone found on a prehistoric brokenbuntu box.
for i in security/sandbox/chromium/sandbox/linux/system_headers/*_linux_syscalls.h; do
    echo '#include <asm/unistd.h>' >$i
done

echo -n "%google_api_key" > google-api-key
echo -n "%google_default_client_id %google_default_client_secret" > google-oauth-api-key
echo -n "%mozilla_api_key" > mozilla-api-key

export MOZCONFIG=$(pwd)/mozconfig

if [ $(getconf _NPROCESSORS_ONLN) -le 16 ]; then
    export SMP_FLAGS="%{_smp_mflags}"
else
    export SMP_FLAGS="-j 16"
fi

cat << EOF > $MOZCONFIG
ac_add_options --target="%{_target_platform}"
ac_add_options --host="%{_host}"
ac_add_options --prefix="%{_prefix}"
ac_add_options --libdir="%{_libdir}"
mk_add_options MOZILLA_OFFICIAL=1
mk_add_options BUILD_OFFICIAL=1
# mach's job count comes from mk_add_options. A shell export is ignored,
# so cargo used every core (NUM_JOBS=32 on the x86_64 PGO build) and the
# OOM killer killed force-cargo-library-build (ABF 684003).
mk_add_options MOZ_MAKE_FLAGS="$SMP_FLAGS"
export MOZ_SERVICES_SYNC=1
export TAR=gtar
export PYTHON3=%build_py
mk_add_options MOZ_OBJDIR=@TOPSRCDIR@/obj
ac_add_options --enable-default-toolkit=cairo-gtk3-wayland
ac_add_options --with-mozilla-api-keyfile=$(pwd)/mozilla-api-key
ac_add_options --with-google-location-service-api-keyfile=$(pwd)/google-api-key
ac_add_options --with-google-safebrowsing-api-keyfile=$(pwd)/google-api-key
ac_add_options --enable-release
ac_add_options --update-channel=%{update_channel}
ac_add_options --enable-update-channel=%{update_channel}
ac_add_options --with-distribution-id=org.openmandriva
ac_add_options --enable-optimize="-O3"
# Distro builds use system toolchains and libraries, not mach bootstrap
# sysroots (which reject --with-system-nspr/nss among others).
ac_add_options --disable-bootstrap
ac_add_options --with-system-nspr
ac_add_options --with-system-nss
ac_add_options --with-system-zlib
ac_add_options --enable-necko-wifi
ac_add_options --with-system-libevent
ac_add_options --with-system-icu
ac_add_options --with-system-libvpx
ac_add_options --with-system-webp
ac_add_options --with-system-av1
ac_add_options --with-system-pipewire
ac_add_options --with-system-gbm
ac_add_options --with-system-libdrm
ac_add_options --with-system-pixman
ac_add_options --disable-updater
ac_add_options --disable-tests
ac_add_options --disable-debug
ac_add_options --disable-debug-symbols
ac_add_options --enable-official-branding
ac_add_options --enable-libproxy
ac_add_options --with-system-jpeg
ac_add_options --with-system-png
# System HarfBuzz deferred (visibility/link issues with -fvisibility=hidden).
#ac_add_options --with-system-harfbuzz
ac_add_options --enable-jemalloc
ac_add_options --enable-replace-malloc
ac_add_options --disable-crashreporter
ac_add_options --enable-pulseaudio
ac_add_options --enable-webrtc
ac_add_options --with-system-ffi
ac_add_options --with-unsigned-addon-scopes=app,system
ac_add_options --allow-addon-sideload
ac_add_options --with-wasi-sysroot=/usr/wasm32-wasip1
%ifarch %{aarch64}
# doesnt seem to compile
#ac_add_options --enable-rust-simd
%endif
%ifarch %{arm}
ac_add_options --enable-skia
ac_add_options --disable-webrtc
ac_add_options --disable-elf-hack
%endif
%if %{with valgrind}
ac_add_options --with-valgrind
%endif
export LLVM_PROFDATA="llvm-profdata"
export AR="llvm-ar"
export NM="llvm-nm"
export RANLIB="llvm-ranlib"
# (tpg) use LLD if build with LLVM/clang
ac_add_options --enable-linker=lld
%if %{with pgo}
ac_add_options MOZ_PGO=1
%endif
ac_add_options --disable-lto

# We don't care about binary compatibility
# with prehistoric libstdc++ versions. No need
# to bloat things
unset MOZ_STDCXX_COMPAT
EOF

%if %{with qt}
# Second mozconfig for the Qt build: same options, different toolkit and objdir.
sed -e 's!--enable-default-toolkit=cairo-gtk3-wayland!--enable-default-toolkit=cairo-qt!' \
    -e 's!MOZ_OBJDIR=@TOPSRCDIR@/obj!MOZ_OBJDIR=@TOPSRCDIR@/obj-qt!' \
    $MOZCONFIG > $MOZCONFIG-qt
%endif

%build
%global optflags %{optflags} -g0

%global optflags %{optflags} -Wno-error=c++11-narrowing-const-reference 
%global optflags %{optflags} -Qunused-arguments -g0 -fno-lto

#(tpg) do not use serverbuild or serverbuild_hardened macros
# because compile will fail of missing -fPIC  :)
%set_build_flags

%if 0%{?use_bundled_cbindgen}
mkdir -p my_rust_vendor
cd my_rust_vendor
%{__tar} xf %{SOURCE2}
mkdir -p .cargo
cat > .cargo/config <<EOL
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "$(pwd)"
EOL

env CARGO_HOME=.cargo cargo install cbindgen
export PATH=$(pwd)/.cargo/bin:$PATH
cd -
%endif

export MOZ_NOSPAM=1
export MOZ_SERVICES_SYNC=1
export MACH_NO_WRITE_TIMES=1
# CPython 3.15 enables its experimental JIT by default. That JIT
# segfaults in mozpack JarStruct while packager.py writes omni.ja
# (ABF 682552 and 682553, _PyJIT_Entry). PYTHON_JIT=0 turns it off.
# Passing -X jit=0 does not: unknown -X options stay enabled.
export PYTHON_JIT=0
export LDFLAGS="${LDFLAGS:+$LDFLAGS }%{build_ldflags} -Wl,--no-keep-memory"
export RUSTFLAGS="-Cdebuginfo=0"

# (tpg) re-use already existing user profile
export MOZ_ALLOW_DOWNGRADE=1

%if %{with system_python}
# FIXME We should enable system python, but need to sort out dependencies
# Current status: builds locally on developer boxes, but fails inside abf
# (tpg) use system python
export MACH_USE_SYSTEM_PYTHON=1
# FF seems to always sees its own in-tree stuff before system versions.
# Remove obsolete bits and pieces that don't actually work with system
# bits it does try to use...
rm -rf third_party/python/{aiohttp,colorama,jsonschema,multidict,pip,pip_tools,ply,pyrsistent,setuptools,wheel,yarl,zipp}
%endif

# Default (GTK) build
# Show the config just for debugging
export MOZCONFIG=$(pwd)/mozconfig
cat $MOZCONFIG

%if %{with pgo}
# pipefail: without it, "| cat -" makes the pipeline always succeed and
# rpm proceeds to %%install with a half-built tree (ABF build 629385).
set -o pipefail
GDK_BACKEND=x11 xvfb-run %build_py ./mach build -v  2>&1 | cat -
%else
%build_py ./mach build -v
%endif

%if %{with qt}
# Second, separate Qt build (double build, WebKitGTK-style)
export MOZCONFIG=$(pwd)/mozconfig-qt
cat $MOZCONFIG

%if %{with pgo}
set -o pipefail
QT_QPA_PLATFORM=xcb GDK_BACKEND=x11 xvfb-run %build_py ./mach build -v  2>&1 | cat -
%else
%build_py ./mach build -v
%endif
%endif

%install
# The build script's environment does not carry into this script.
# packager.py hits the same CPython JIT segfault without this.
export PYTHON_JIT=0

# Make sure locale works for langpacks
%{__cat} > obj/dist/bin/browser/defaults/preferences/firefox-l10n.js << EOF
pref("general.useragent.locale", "chrome://global/locale/intl.properties");
EOF

make -C obj/browser/installer STRIP=/bin/true MOZ_PKG_FATAL_WARNINGS=0

# Copy files to buildroot
mkdir -p %{buildroot}%{mozillalibdir}
cp -rf obj/dist/firefox/* %{buildroot}%{mozillalibdir}

mkdir -p  %{buildroot}%{_bindir}

cat > %{buildroot}%{_bindir}/firefox <<'EOF'
#!/bin/sh
# (tpg) do not create new user profiles on each upgrade, use exsting one
export MOZ_LEGACY_PROFILES=1

if [ "${XDG_SESSION_TYPE:-}" = wayland ]; then
	export MOZ_ENABLE_WAYLAND=1
	exec %{mozillalibdir}/firefox "$@"
else
	export MOZ_DISABLE_WAYLAND=1
	exec %{mozillalibdir}/firefox "$@"
fi
EOF
chmod +x %{buildroot}%{_bindir}/firefox

cd %{buildroot}%{_bindir}
    ln -sf firefox mozilla-firefox
cd -

mkdir -p %{buildroot}%{mozillalibdir}/browser/defaults/preferences/
install -m 644 %{SOURCE9} %{buildroot}%{mozillalibdir}/browser/defaults/preferences/kde.js

# Create and own %_libdir/mozilla/plugins & firefox extensions directories
mkdir -p %{buildroot}%{pluginsdir}
mkdir -p %{buildroot}%{_libdir}/mozilla/extensions/%{firefox_appid}
mkdir -p %{buildroot}%{_datadir}/mozilla/extensions/%{firefox_appid}

# (tpg) desktop entry
mkdir -p %{buildroot}%{_datadir}/applications
install -m 644 %{SOURCE4} %{buildroot}%{_datadir}/applications/%{name}.desktop

# (tpg) icons
mkdir -p %{buildroot}/%{mozillalibdir}/icons
cp %{buildroot}%{mozillalibdir}/browser/chrome/icons/default/default16.png %{buildroot}/%{mozillalibdir}/icons/
for i in 16 22 24 32 48 256; do
# (cg) Not all icon sizes are installed with make install, so just redo it here.
    install -m 644 browser/branding/official/default$i.png %{buildroot}%{mozillalibdir}/browser/chrome/icons/default/default$i.png
    mkdir -p %{buildroot}%{_iconsdir}/hicolor/"$i"x"$i"/apps
    ln -sf %{mozillalibdir}/browser/chrome/icons/default/default$i.png %{buildroot}%{_iconsdir}/hicolor/"$i"x"$i"/apps/%{name}.png ;
done

mkdir -p %{buildroot}{%{_liconsdir},%{_iconsdir},%{_miconsdir}}
ln -sf %{mozillalibdir}/browser/chrome/icons/default/default48.png %{buildroot}%{_liconsdir}/%{name}.png
ln -sf %{mozillalibdir}/browser/chrome/icons/default/default32.png %{buildroot}%{_iconsdir}/%{name}.png
ln -sf %{mozillalibdir}/browser/chrome/icons/default/default16.png %{buildroot}%{_miconsdir}/%{name}.png

# exclusions
rm -f %{buildroot}%{mozillalibdir}/README.txt
rm -f %{buildroot}%{mozillalibdir}/removed-files
rm -f %{buildroot}%{mozillalibdir}/precomplete

# display icon for Firefox button
mkdir -p %{buildroot}%{mozillalibdir}/browser/defaults/profile/chrome
cat << EOF > %{buildroot}%{mozillalibdir}/browser/defaults/profile/chrome/userChrome.css
#appmenu-toolbar-button {
  list-style-image: url("chrome://branding/content/icon16.png");
}
EOF

# Default firefox config
install -Dvm644 %{SOURCE12} %{buildroot}%{mozillalibdir}/browser/defaults/preferences/vendor.js

# use the system myspell dictionaries
rm -fr %{buildroot}%{mozillalibdir}/dictionaries
#ln -s %{_datadir}/hunspell %{buildroot}%{mozillalibdir}/dictionaries
ln -s %{_datadir}/dict/mozilla/ %{buildroot}%{mozillalibdir}/dictionaries

# (lm) touch and %ghost bookmarks.html to a proper uninstall
touch %{buildroot}%{mozillalibdir}/browser/defaults/profile/bookmarks.html

# search engines
mkdir -p %{buildroot}%{mozillalibdir}/distribution/searchplugins/common
cp -f %{SOURCE5} %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/jamendo.xml
cp -f %{SOURCE6} %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/exalead.xml
cp -f %{SOURCE8} %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/askcom.xml
cp -f %{SOURCE10} %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/yandex.xml

# Correct distro values on search engines
sed -i 's/@DISTRO_VALUE@/ffx/' %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/askcom.xml
sed -i 's/@DISTRO_VALUE@//' %{buildroot}%{mozillalibdir}/distribution/searchplugins/common/exalead.xml

## (crazy) why the appid? not used since 57.0 or so
## also what is the magic of that _extdir ? does not make any sense..
mkdir -p %{buildroot}%{_sys_macros_dir}
cat <<FIN >%{buildroot}%{_sys_macros_dir}/%{name}.macros
# Macros from %{name} package
%%firefox_major              %{version}
%%firefox_version            %{version}%{?beta:-0.%{beta}}
%%firefox_mozillapath        %{mozillalibdir}
%%firefox_pluginsdir         %{pluginsdir}
%%firefox_appid              \{ec8030f7-c20a-464f-9b0e-13a3a9e97384\}
%%firefox_extdir             %%(if [ "%%_target_cpu" = "noarch" ]; then echo %%{_datadir}/mozilla/extensions/%%{firefox_appid}; else echo %%{_libdir}/mozilla/extensions/%%{firefox_appid}; fi)
FIN

%if %{with qt}
cat <<FIN >>%{buildroot}%{_sys_macros_dir}/%{name}.macros
%%firefox_mozillapath_qt     %{mozillalibdir_qt}
FIN
%endif

# Convert rpm macros to bash variables
%{expand:%(for lang in %{langlist}; do echo "language_$lang=%%{language_$lang}"; done)}

mkdir -p %{buildroot}%{firefox_langdir}/

# Install all languages
for lang in %{langlist}; do
    language="language_$lang"
    language=${!language}

# l10n
    cp %{_sourcedir}/${language}.xpi %{buildroot}%{firefox_langdir}/langpack-${language}@firefox.mozilla.org.xpi
done

# Add distribution.ini
mkdir -p %{buildroot}%{mozillalibdir}/distribution
cp %{SOURCE21} %{buildroot}%{mozillalibdir}/distribution

%if %{with qt}
# ---------------------------------------------------------------------------
# Qt build: install the second (obj-qt) build into its own tree and apply the
# same distro customizations as the default build.
# ---------------------------------------------------------------------------

# Make sure locale works for langpacks
%{__cat} > obj-qt/dist/bin/browser/defaults/preferences/firefox-l10n.js << EOF
pref("general.useragent.locale", "chrome://global/locale/intl.properties");
EOF

make -C obj-qt/browser/installer STRIP=/bin/true MOZ_PKG_FATAL_WARNINGS=0

# Copy files to buildroot
mkdir -p %{buildroot}%{mozillalibdir_qt}
cp -rf obj-qt/dist/firefox/* %{buildroot}%{mozillalibdir_qt}

cat > %{buildroot}%{_bindir}/firefox-qt <<'EOF'
#!/bin/sh
# (tpg) do not create new user profiles on each upgrade, use exsting one
export MOZ_LEGACY_PROFILES=1
exec %{mozillalibdir_qt}/firefox "$@"
EOF
chmod +x %{buildroot}%{_bindir}/firefox-qt

mkdir -p %{buildroot}%{mozillalibdir_qt}/browser/defaults/preferences/
install -m 644 %{SOURCE9} %{buildroot}%{mozillalibdir_qt}/browser/defaults/preferences/kde.js

# (tpg) icons
mkdir -p %{buildroot}/%{mozillalibdir_qt}/icons
cp %{buildroot}%{mozillalibdir_qt}/browser/chrome/icons/default/default16.png %{buildroot}/%{mozillalibdir_qt}/icons/
for i in 16 22 24 32 48 256; do
# (cg) Not all icon sizes are installed with make install, so just redo it here.
    install -m 644 browser/branding/official/default$i.png %{buildroot}%{mozillalibdir_qt}/browser/chrome/icons/default/default$i.png
done

# exclusions
rm -f %{buildroot}%{mozillalibdir_qt}/README.txt
rm -f %{buildroot}%{mozillalibdir_qt}/removed-files
rm -f %{buildroot}%{mozillalibdir_qt}/precomplete

# display icon for Firefox button
mkdir -p %{buildroot}%{mozillalibdir_qt}/browser/defaults/profile/chrome
cat << EOF > %{buildroot}%{mozillalibdir_qt}/browser/defaults/profile/chrome/userChrome.css
#appmenu-toolbar-button {
  list-style-image: url("chrome://branding/content/icon16.png");
}
EOF

# Default firefox config
install -Dvm644 %{SOURCE12} %{buildroot}%{mozillalibdir_qt}/browser/defaults/preferences/vendor.js

# use the system myspell dictionaries
rm -fr %{buildroot}%{mozillalibdir_qt}/dictionaries
ln -s %{_datadir}/dict/mozilla/ %{buildroot}%{mozillalibdir_qt}/dictionaries

# (lm) touch and %ghost bookmarks.html to a proper uninstall
touch %{buildroot}%{mozillalibdir_qt}/browser/defaults/profile/bookmarks.html

# search engines
mkdir -p %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common
cp -f %{SOURCE5} %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/jamendo.xml
cp -f %{SOURCE6} %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/exalead.xml
cp -f %{SOURCE8} %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/askcom.xml
cp -f %{SOURCE10} %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/yandex.xml

# Correct distro values on search engines
sed -i 's/@DISTRO_VALUE@/ffx/' %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/askcom.xml
sed -i 's/@DISTRO_VALUE@//' %{buildroot}%{mozillalibdir_qt}/distribution/searchplugins/common/exalead.xml

# Add distribution.ini
mkdir -p %{buildroot}%{mozillalibdir_qt}/distribution
cp %{SOURCE21} %{buildroot}%{mozillalibdir_qt}/distribution
%endif

%pre
if [ -d %{mozillalibdir}/dictionaries ]; then
    rm -fr %{mozillalibdir}/dictionaries
fi

%post
if [ "$(readlink %{mozillalibdir}/browser/defaults/profile/bookmarks.html)" != "%{_datadir}/mdk/bookmarks/mozilla/bookmarks.html" ]; then
    rm -rf %{mozillalibdir}/browser/defaults/profile/bookmarks.html
    ln -s -f %{_datadir}/mdk/bookmarks/mozilla/bookmarks.html %{mozillalibdir}/browser/defaults/profile/bookmarks.html
fi

%if %{with qt}
%pre qt
if [ -d %{mozillalibdir_qt}/dictionaries ]; then
    rm -fr %{mozillalibdir_qt}/dictionaries
fi

%post qt
if [ "$(readlink %{mozillalibdir_qt}/browser/defaults/profile/bookmarks.html)" != "%{_datadir}/mdk/bookmarks/mozilla/bookmarks.html" ]; then
    rm -rf %{mozillalibdir_qt}/browser/defaults/profile/bookmarks.html
    ln -s -f %{_datadir}/mdk/bookmarks/mozilla/bookmarks.html %{mozillalibdir_qt}/browser/defaults/profile/bookmarks.html
fi
%endif

%files
%{_bindir}/%{name}
%{_bindir}/mozilla-firefox
%{_iconsdir}/hicolor/*/apps/*.png
%{_miconsdir}/%{name}.png
%{_iconsdir}/%{name}.png
%{_liconsdir}/%{name}.png
%{_datadir}/applications/*.desktop
%{_libdir}/%{name}-%{version}*
# (tpg) it is already owned
#%ghost %{mozillalibdir}/browser/defaults/profile/bookmarks.html
%dir %{_libdir}/mozilla
%dir %{pluginsdir}
%dir %{_libdir}/mozilla/extensions
%dir %{_libdir}/mozilla/extensions/%{firefox_appid}
%dir %{_datadir}/mozilla/extensions/%{firefox_appid}

%if %{with qt}
%files qt
%{_bindir}/firefox-qt
%{mozillalibdir_qt}/
%endif

%files devel
%{_sys_macros_dir}/%{name}.macros
