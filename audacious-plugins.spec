# TODO:
# - stop subpackages madness
#
# Conditional build:
%bcond_without	bs2b		# BS2B effect plugin
%bcond_with	jack1		# use JACK 1 (0.12x) instead of JACK 2 (1.9.x)
#
%define		audver	4.6.2
Summary:	Plugins for Audacious media player (metapackage)
Summary(pl.UTF-8):	Wtyczki dla odtwarzacza multimedialnego Audacious (metapakiet)
Name:		audacious-plugins
Version:	4.6.2
Release:	1
License:	GPL v2+, LGPL v2+, GPL v3, MIT, BSD (see individual plugins)
Group:		X11/Applications/Sound
Source0:	https://distfiles.audacious-media-player.org/%{name}-%{version}.tar.bz2
# Source0-md5:	248883171bc31941b6e741d6318c7e79
Source1:	audacious-gtk.desktop
Source2:	audacious.desktop
URL:		https://audacious-media-player.org/
BuildRequires:	Qt6Core-devel >= 6.2
BuildRequires:	Qt6Gui-devel >= 6.2
# audacious-qt/qtaudio part
BuildRequires:	Qt6Multimedia-devel >= 6.2
# general-streamtuner
BuildRequires:	Qt6Network-devel >= 6.2
# audacious-qt/gl-spectrum-qt part
BuildRequires:	Qt6OpenGL-devel >= 6.2
BuildRequires:	Qt6Svg-devel >= 6.2
BuildRequires:	Qt6Widgets-devel >= 6.2
BuildRequires:	audacious-devel >= %{audver}
BuildRequires:	audacious-libs-gtk-devel >= %{audver}
BuildRequires:	audacious-libs-qt-devel >= %{audver}
BuildRequires:	gcc >= 5:3.2
BuildRequires:	gettext-tools >= 0.18.1
# -std=gnu++17
BuildRequires:	libstdc++-devel >= 6:7
BuildRequires:	meson >= 0.59
BuildRequires:	pkgconfig
BuildRequires:	rpm-build >= 4.6
BuildRequires:	sed >= 4.0
BuildRequires:	xcb-proto
### for plugins
# visualization-gl-spectrum
BuildRequires:	OpenGL-GLX-devel
BuildRequires:	OpenGL-devel
# output-sdlout (could be also SDL2-devel >= 2.0)
BuildRequires:	SDL3-devel >= 3.2.0
# input-adplug
BuildRequires:	adplug-devel
# input-amidi (>= 1.0), output-alsa (>= 1.0.16)
BuildRequires:	alsa-lib-devel >= 1.0.16
# general-ampache
BuildRequires:	ampache_browser-devel >= 1
# general-aosd
BuildRequires:	cairo-devel >= 1.2.4
# general-scrobbler
BuildRequires:	curl-devel >= 7.9.7
# input-flacng (>= 1.2.1), output-file (>= 1.1.3)
BuildRequires:	flac-devel >= 1.2.1
# input-aac
BuildRequires:	faad2-devel >= 2
# input-ffaudio (libavcodec >= 58.54.100, libavformat >= 58.29.100, libavutil >= 56.31.100)
BuildRequires:	ffmpeg-devel >= 4.2
# input-amidi
BuildRequires:	fluidsynth-devel >= 2.0.0
# general-notify
BuildRequires:	gdk-pixbuf2-devel >= 2.26
# AUD_COMMON_PROGS (>= 2.32), general-lyricwiki (>= 2.14), general-mpris2 (>= 2.30), transport-gio (>= 2.22)
BuildRequires:	glib2-devel >= 1:2.32
# general-hotkey
BuildRequires:	gtk+3-devel >= 3.24
# output-jack
%if %{with jack1}
BuildRequires:	jack-audio-connection-kit-devel < 1.0
BuildRequires:	jack-audio-connection-kit-devel >= 0.120.1
%else
BuildRequires:	jack-audio-connection-kit-devel >= 1.9.7
%endif
# general-lyrics-gtk
BuildRequires:	json-glib-devel >= 1.0
# output-file
BuildRequires:	lame-libs-devel
# input-adplug
BuildRequires:	libbinio-devel >= 1.4
# effect-bs2b
%{?with_bs2b:BuildRequires:	libbs2b-devel >= 3.0.0}
# input-cdaudio-ng
BuildRequires:	libcddb-devel >= 1.2.1
BuildRequires:	libcdio-devel >= 0.90
BuildRequires:	libcdio-paranoia-devel >= 0.90
# container-cuesheet
BuildRequires:	libcue-devel >= 2.0
# transport-mms
BuildRequires:	libmms-devel >= 0.3
# input-modplug
BuildRequires:	libmodplug-devel
# input-openmpt
BuildRequires:	libopenmpt-devel >= 0.3
# input-madplug
BuildRequires:	libmpg123-devel >= 1.12
# general-notify
BuildRequires:	libnotify-devel >= 0.7
# input-opus
BuildRequires:	opus-devel >= 1.0.1
BuildRequires:	opusfile-devel >= 0.4
# input-vorbis
BuildRequires:	libogg-devel >= 2:1.0
# effect-resample, effect-speed-pitch, output-jack
BuildRequires:	libsamplerate-devel
# input-sid (or libsidplayfp-devel >= 3.0 + libresidfp >= 1.0)
BuildRequires:	libsidplayfp-devel >= 2.1
# input-sndfile
BuildRequires:	libsndfile-devel >= 0.19
# input-vorbis (>= 1.0), output-file
BuildRequires:	libvorbis-devel >= 1:1.0
# container-xspf
BuildRequires:	libxml2-devel >= 2.0
# general-lirc
BuildRequires:	lirc-devel
# transport-neon
BuildRequires:	neon-devel >= 0.27
# general-aosd
BuildRequires:	pango-devel >= 1:1.14.7
# output-pipewire
BuildRequires:	pipewire-devel >= 0.3.33
# output-pulseaudio
BuildRequires:	pulseaudio-devel >= 0.9.11
# effect-sox-resampler
BuildRequires:	soxr-devel
# input-wavpack
BuildRequires:	wavpack-devel >= 4.31
# visualization-gl-spectrum
BuildRequires:	xorg-lib-libX11-devel
# general-aosd (aosd-xcomp option)
BuildRequires:	xorg-lib-libXcomposite-devel
# general-aosd
BuildRequires:	xorg-lib-libXrender-devel
# input-console
BuildRequires:	zlib-devel
Requires:	audacious-container-asx%{?_isa} = %{version}-%{release}
Requires:	audacious-container-cuesheet%{?_isa} = %{version}-%{release}
Requires:	audacious-container-m3u%{?_isa} = %{version}-%{release}
Requires:	audacious-container-pl%{?_isa} = %{version}-%{release}
Requires:	audacious-container-pls%{?_isa} = %{version}-%{release}
Requires:	audacious-container-xspf%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-audiocompress%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-bitcrusher%{?_isa} = %{version}-%{release}
%{?with_bs2b:Requires:	audacious-effect-bs2b%{?_isa} = %{version}-%{release}}
Requires:	audacious-effect-crossfade%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-crystalizer%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-echo%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-mixer%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-resample%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-silence-removal%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-sox-resampler%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-speed-pitch%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-stereo%{?_isa} = %{version}-%{release}
Requires:	audacious-effect-voice_removal%{?_isa} = %{version}-%{release}
Requires:	audacious-general-aosd%{?_isa} = %{version}-%{release}
Requires:	audacious-general-cd-menu-items%{?_isa} = %{version}-%{release}
Requires:	audacious-general-lirc%{?_isa} = %{version}-%{release}
Requires:	audacious-general-mpris2%{?_isa} = %{version}-%{release}
Requires:	audacious-general-scrobbler%{?_isa} = %{version}-%{release}
Requires:	audacious-general-song-change%{?_isa} = %{version}-%{release}
Requires:	audacious-input-aac%{?_isa} = %{version}-%{release}
Requires:	audacious-input-adplug%{?_isa} = %{version}-%{release}
Requires:	audacious-input-amidi%{?_isa} = %{version}-%{release}
Requires:	audacious-input-cdaudio-ng%{?_isa} = %{version}-%{release}
Requires:	audacious-input-console%{?_isa} = %{version}-%{release}
Requires:	audacious-input-ffaudio%{?_isa} = %{version}-%{release}
Requires:	audacious-input-flacng%{?_isa} = %{version}-%{release}
Requires:	audacious-input-madplug%{?_isa} = %{version}-%{release}
Requires:	audacious-input-metronom%{?_isa} = %{version}-%{release}
Requires:	audacious-input-modplug%{?_isa} = %{version}-%{release}
Requires:	audacious-input-openmpt%{?_isa} = %{version}-%{release}
Requires:	audacious-input-opus%{?_isa} = %{version}-%{release}
Requires:	audacious-input-psf2%{?_isa} = %{version}-%{release}
Requires:	audacious-input-sid%{?_isa} = %{version}-%{release}
Requires:	audacious-input-sndfile%{?_isa} = %{version}-%{release}
Requires:	audacious-input-tonegen%{?_isa} = %{version}-%{release}
Requires:	audacious-input-vorbis%{?_isa} = %{version}-%{release}
Requires:	audacious-input-vtx%{?_isa} = %{version}-%{release}
Requires:	audacious-input-wavpack%{?_isa} = %{version}-%{release}
Requires:	audacious-input-xsf%{?_isa} = %{version}-%{release}
Requires:	audacious-output-alsa%{?_isa} = %{version}-%{release}
Requires:	audacious-output-file%{?_isa} = %{version}-%{release}
Requires:	audacious-output-jack%{?_isa} = %{version}-%{release}
Requires:	audacious-output-pipewire%{?_isa} = %{version}-%{release}
Requires:	audacious-output-pulseaudio%{?_isa} = %{version}-%{release}
Requires:	audacious-output-sdlout%{?_isa} = %{version}-%{release}
Requires:	audacious-transport-gio%{?_isa} = %{version}-%{release}
Requires:	audacious-transport-mms%{?_isa} = %{version}-%{release}
Requires:	audacious-transport-neon%{?_isa} = %{version}-%{release}
Obsoletes:	audacious-general-alarm < 4.3
Obsoletes:	bmp-extra-plugins < 1
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
GUI-independet plugins for Audacious media player (metapackage).

%description -l pl.UTF-8
Niezależne od graficznego interfejsu wtyczki dla odtwarzacza
multimedialnego Audacious (metapakiet).

%package -n audacious-container-asx
Summary:	Audacious media player - ASX container plugin
Summary(pl.UTF-8):	Wtyczka list ASX dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-container-asx
This plugin adds support for playlists in ASX format.

%description -n audacious-container-asx -l pl.UTF-8
Ta wtyczka dodaje obsługę list odtwarzania w formacie ASX.

%package -n audacious-container-cuesheet
Summary:	Audacious media player - cue container plugin
Summary(pl.UTF-8):	Wtyczka list cue dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libcue%{?_isa} >= 2.0
Obsoletes:	audacious-input-cuesheet < 2.1
Obsoletes:	audacious-input-cuesheet_ng < 2.3

%description -n audacious-container-cuesheet
Cue Sheet list plugin for Audacious media player.

%description -n audacious-container-cuesheet -l pl.UTF-8
Wtyczka list odtwarzania w formacie Cue Sheet dla dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-container-m3u
Summary:	Audacious media player - M3U container plugin
Summary(pl.UTF-8):	Wtyczka list M3U dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-container-m3u
This plugin adds support for playlists in M3U format.

%description -n audacious-container-m3u -l pl.UTF-8
Ta wtyczka dodaje obsługę list odtwarzania w formacie M3U.

%package -n audacious-container-pl
Summary:	Audacious media player - Audacious playlist format plugin
Summary(pl.UTF-8):	Wtyczka playlist dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-container-pl
This plugin adds support for Audacious playlists format.

%description -n audacious-container-pl -l pl.UTF-8
Ta wtyczka dodaje obsługę list odtwarzania w formacie własnym
odtwarzacza Audacious.

%package -n audacious-container-pls
Summary:	Audacious media player - PLS container plugin
Summary(pl.UTF-8):	Wtyczka list PLS dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-container-pls
This plugin adds support for playlists in PLS format.

%description -n audacious-container-pls -l pl.UTF-8
Ta wtyczka dodaje obsługę list odtwarzania w formacie PLS.

%package -n audacious-container-xspf
Summary:	Audacious media player - XSPF plugin
Summary(pl.UTF-8):	Wtyczka XSPF odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-container-xspf
This plugin adds support for playlists in XSPF format.

%description -n audacious-container-xspf -l pl.UTF-8
Ta wtyczka dodaje obsługę list odtwarzania w formacie XSPF.

%package -n audacious-effect-audiocompress
Summary:	Audacious media player - audiocompress plugin
Summary(pl.UTF-8):	Wtyczka audiocompress odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-audiocompress
Dynamic range compression plugin for Audacious media player.

%description -n audacious-effect-audiocompress -l pl.UTF-8
Wtyczka kompresji dynamiki dźwięku dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-effect-background-music
Summary:	Audacious media player - Background music effect plugin
Summary(pl.UTF-8):	Wtyczka Background music dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-background-music
Background music (equal loudness) Plugin for Audacious

%description -n audacious-effect-background-music -l pl.UTF-8
Wtyczka Background music (jednakowa głośność) dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-effect-bitcrusher
Summary:	Audacious media player - Bitcrusher effect plugin
Summary(pl.UTF-8):	Wtyczka bitcrusher dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-bitcrusher
Bitcrusher plugin for Audacious media player.

%description -n audacious-effect-bitcrusher -l pl.UTF-8
Wtyczka bitcrusher dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-bs2b
Summary:	Audacious media player - BS2B effect plugin
Summary(pl.UTF-8):	Wtyczka efektu BS2B dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libbs2b%{?_isa} >= 3.0.0

%description -n audacious-effect-bs2b
BS2B (Bauer stereophonic-to-binaural DSP) effect plugin for Audacious
media player.

%description -n audacious-effect-bs2b -l pl.UTF-8
Wtyczka efektu BS2B (DSP stereofoniczno-dwuusznego Bauera) dla
odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-crossfade
Summary:	Audacious media player - crossfade effect plugin
Summary(pl.UTF-8):	Wtyczka efektu crossfade dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	audacious-output-crossfade < 1.1
Obsoletes:	bmp-output-crossfade < 1

%description -n audacious-effect-crossfade
Crossfade effect plugin for Audacious media player.

%description -n audacious-effect-crossfade -l pl.UTF-8
Wtyczka efektu crossfade dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-crystalizer
Summary:	Audacious media player - crystalizer plugin
Summary(pl.UTF-8):	Wtyczka crystalizer dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-crystalizer
crystalizer plugin for Audacious media player.

%description -n audacious-effect-crystalizer -l pl.UTF-8
Wtyczka crystalizer dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-echo
Summary:	Audacious media player - echo effect plugin
Summary(pl.UTF-8):	Wtyczka efektu echo dla odtwarzacza multimedialnego Audacious
License:	unknown
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-echo
echo effect plugin for Audacious media player.

%description -n audacious-effect-echo -l pl.UTF-8
Wtyczka efektu echo dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-ladspa
Summary:	Audacious media player - LADSPA host plugin
Summary(pl.UTF-8):	Wtyczka hosta LADSPA dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} >= %{audver}

%description -n audacious-effect-ladspa
LADSPA host plugin for Audacious media player. It allows to use LADSPA
plugins for effects in Audacious.

%description -n audacious-effect-ladspa -l pl.UTF-8
Wtyczka hosta LADSPA dla odtwarzacza multimedialnego Audacious.
Pozwala na używanie wtyczek LADSPA jako efektów w odtwarzaczu
Audacious.

%package -n audacious-effect-mixer
Summary:	Audacious media player - mixer plugin
Summary(pl.UTF-8):	Wtyczka mixer dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-mixer
Channel mixer plugin for Audacious media player.

%description -n audacious-effect-mixer -l pl.UTF-8
Wtyczka miksera kanałów dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-resample
Summary:	Audacious media player - resample plugin
Summary(pl.UTF-8):	Wtyczka resample dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-resample
Sample rate converter plugin for Audacious media player.

%description -n audacious-effect-resample -l pl.UTF-8
Wtyczka konwertera częstotliwości próbkowania dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-effect-silence-removal
Summary:	Audacious media player - silence-removal plugin
Summary(pl.UTF-8):	Wtyczka usuwająca ciszę dla odtwarzacza multimedialnego Audacious.
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-silence-removal
Silence removal plugin for Audacious media player.

%description -n audacious-effect-silence-removal -l pl.UTF-8
Wtyczka usuwająca ciszę dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-sox-resampler
Summary:	Audacious media player - sox-resampler plugin
Summary(pl.UTF-8):	Wtyczka sox-resampler dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-sox-resampler
SoX based sample rate converter plugin for Audacious media player.

%description -n audacious-effect-sox-resampler -l pl.UTF-8
Oparta na SoX wtyczka konwertera częstotliwości próbkowania dla
odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-speed-pitch
Summary:	Audacious media player - speed-pitch plugin
Summary(pl.UTF-8):	Wtyczka speed-pitch dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	audacious-effect-sndstretch < 3.3

%description -n audacious-effect-speed-pitch
Speed and pitch effect plugin for Audacious media player.

%description -n audacious-effect-speed-pitch -l pl.UTF-8
Wtyczka efektu odtwarzacza multimedialnego Audacious pozwalająca na
zmianę szybkości i wysokości dźwięków.

%package -n audacious-effect-stereo
Summary:	Audacious media player - stereo plugin
Summary(pl.UTF-8):	Wtyczka stereo dla odtwarzacza multimedialnego Audacious
License:	unknown
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-stereo
Stereo plugin for Audacious media player.

%description -n audacious-effect-stereo -l pl.UTF-8
Wtyczka stereo dla odtwarzacza multimedialnego Audacious.

%package -n audacious-effect-voice_removal
Summary:	Audacious media player - voice_removal plugin
Summary(pl.UTF-8):	Wtyczka voice_removal dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-effect-voice_removal
Voice removal plugin for Audacious media player.

%description -n audacious-effect-voice_removal -l pl.UTF-8
Wtyczka usuwająca głos dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-albumart
Summary:	Audacious media player - albumart plugin
Summary(pl.UTF-8):	Wtyczka albumart dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-general-albumart
Album art plugin for Audacious media player.

%description -n audacious-general-albumart -l pl.UTF-8
Wtyczka prezentująca okładki albumów dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-albumart-qt
Summary:	Audacious media player - albumart-qt plugin
Summary(pl.UTF-8):	Wtyczka albumart-qt dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-albumart-qt
Album art plugin for Audacious media player - for QT interface.

%description -n audacious-general-albumart-qt -l pl.UTF-8
Wtyczka prezentująca okładki albumów dla odtwarzacza multimedialnego
Audacious. Wersja dla inferfejsu QT.

%package -n audacious-general-ampache
Summary:	Audacious media player - ampache plugin
Summary(pl.UTF-8):	Wtyczka ampache dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-general-ampache
Ampache Browser plugin for Audacious media player.

%description -n audacious-general-ampache -l pl.UTF-8
Wtyczka przeglądarki Ampache dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-aosd
Summary:	Audacious media player - aosd plugin
Summary(pl.UTF-8):	Wtyczka aosd dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	cairo%{?_isa} >= 1.2.4
Requires:	pango%{?_isa} >= 1:1.14.7

%description -n audacious-general-aosd
OSD (On-Screen Display) plugin for Audacious media player.

%description -n audacious-general-aosd -l pl.UTF-8
Wtyczka OSD (wyświetlacza na ekranie) dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-filebrowser
Summary:	Audacious media player - filebrowser plugin
Summary(pl.UTF-8):	Wtyczka filebrowser dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-general-filebrowser
Filebrowser plugin for Audacious media player.

%description -n audacious-general-filebrowser -l pl.UTF-8
Wtyczka do przeglądania plików dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-filebrowser-qt
Summary:	Audacious media player - filebrowser-qt plugin
Summary(pl.UTF-8):	Wtyczka filebrowser-qt dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-filebrowser-qt
Filebrowser plugin for Audacious media player - for QT interface.

%description -n audacious-general-filebrowser-qt -l pl.UTF-8
Wtyczka do przeglądania plików dla odtwarzacza multimedialnego
Audacious. Wersja dla inferfejsu QT.

%package -n audacious-general-cd-menu-items
Summary:	Audacious media player - cd-menu-items plugin
Summary(pl.UTF-8):	Wtyczka cd-menu-items dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-general-cd-menu-items
CD menu items plugin for Audacious media player.

%description -n audacious-general-cd-menu-items -l pl.UTF-8
Wtyczka z menu odtwarzacza CD dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-delete-files
Summary:	Audacious media player - delete-files plugin
Summary(pl.UTF-8):	Wtyczka delete-files dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-general-delete-files
A plugin allowing deleting files for for Audacious media player.

%description -n audacious-general-delete-files -l pl.UTF-8
Wtyczka umożliwiająca usuwanie plików z poziomu odtwarzacza
multimedialnego Audacious.

%package -n audacious-general-gtkui
Summary:	Audacious media player - gtkui plugin
Summary(pl.UTF-8):	Wtyczka gtkui dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}
Suggests:	audacious-plugins-gtk%{?_isa} = %{audver}

%description -n audacious-general-gtkui
GTK+ UI plugin for Audacious media player.

%description -n audacious-general-gtkui -l pl.UTF-8
Wtyczka interfejsu graficznego GTK+ dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-qtui
Summary:	Audacious media player - qtui plugins
Summary(pl.UTF-8):	Wtyczki Qtui dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} >= %{audver}
Suggests:	audacious-plugins-qt = %{audver}
Obsoletes:	audacious-qt < 4.0

%description -n audacious-general-qtui
Qt UI plugin for Audacious media player.

%description -n audacious-general-qtui -l pl.UTF-8
Wtyczka interfejsu graficznego QT dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-general-hotkey
Summary:	Audacious media player - hotkey plugin
Summary(pl.UTF-8):	Wtyczka hotkey dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}
Requires:	gtk+3%{?_isa} >= 3.24
Obsoletes:	bmp-general-xf86audio < 1

%description -n audacious-general-hotkey
Global Hotkey plugin for Audacious media player. It allows to control
the player with global key combinations or multimedia keys.

%description -n audacious-general-hotkey -l pl.UTF-8
Wtyczka Global Hotkey dla odtwarzacza multimedialnego Audacious.
Pozwala na sterowanie odtwarzaczem przy użyciu globalnych kombinacji
klawiszy lub klawiszy multimedialnych.

%package -n audacious-general-lirc
Summary:	Audacious media player - lirc plugin
Summary(pl.UTF-8):	Wtyczka lirc dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	bmp-general-lirc < 1

%description -n audacious-general-lirc
LIRC plugin for Audacious media player.

%description -n audacious-general-lirc -l pl.UTF-8
Wtyczka LIRC dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-lyrics-gtk
Summary:	Audacious media player - lyrics-gtk plugin
Summary(pl.UTF-8):	Wtyczka lyrics-gtk dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}
Requires:	json-glib%{?_isa} >= 1.0
Obsoletes:	audacious-general-lyricwiki < 4.1

%description -n audacious-general-lyrics-gtk
Lyrics plugin for Audacious media player. For GTK interface.

%description -n audacious-general-lyrics-gtk -l pl.UTF-8
Wtyczka Lyrics dla odtwarzacza multimedialnego Audacious. Dla
interfejsu GTK.

%package -n audacious-general-lyrics-qt
Summary:	Audacious media player - lyrics-qt plugin
Summary(pl.UTF-8):	Wtyczka lyrics-qt dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}
Obsoletes:	audacious-general-lyricwiki < 4.1
Obsoletes:	audacious-general-lyricwiki-qt < 4.4

%description -n audacious-general-lyrics-qt
Lyrics plugin for Audacious media player. For QT interface.

%description -n audacious-general-lyrics-qt -l pl.UTF-8
Wtyczka Lyrics dla odtwarzacza multimedialnego Audacious. Dla
interfejsu QT.

%package -n audacious-general-mpris2
Summary:	Audacious media player - mpris2 plugin
Summary(pl.UTF-8):	Wtyczka mpris2 dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	glib2%{?_isa} >= 1:2.30

%description -n audacious-general-mpris2
MPRIS 2 server plugin for Audacious media player.

%description -n audacious-general-mpris2 -l pl.UTF-8
Wtyczka serwera MPRIS 2 dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-notify
Summary:	Audacious media player - notify plugin
Summary(pl.UTF-8):	Wtyczka notify dla odtwarzacza multimedialnego Audacious
License:	GPL v3+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} >= %{audver}
Requires:	gdk-pixbuf2%{?_isa} >= 2.26
Requires:	libnotify%{?_isa} >= 0.7

%description -n audacious-general-notify
Desktop notifications plugin for Audacious media player.

%description -n audacious-general-notify -l pl.UTF-8
Wtyczka powiadomień w środowisku graficznym dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-general-playback-history
Summary:	Audacious media player - playback history plugin
Summary(pl.UTF-8):	Wtyczka playback history dla odtwarzacza multimedialnego Audacious
License:	GPL v3+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} >= %{audver}

%description -n audacious-general-playback-history
This plugin tracks and provides access to playback history.

%description -n audacious-general-playback-history -l pl.UTF-8
Ta wtyczka śledzi historię odtwarzania i umożliwia dostęp do niej.

%package -n audacious-general-playback-history-qt
Summary:	Audacious media player - playback history qt plugin
Summary(pl.UTF-8):	Wtyczka playback history qt dla odtwarzacza multimedialnego Audacious
License:	GPL v3+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} >= %{audver}

%description -n audacious-general-playback-history-qt
This plugin tracks and provides access to playback history.

%description -n audacious-general-playback-history-qt -l pl.UTF-8
Ta wtyczka śledzi historię odtwarzania i umożliwia dostęp do niej.

%package -n audacious-general-playlist-manager
Summary:	Audacious media player - playlist-manager plugin
Summary(pl.UTF-8):	Wtyczka playlist-manager dla odtwarzacza multimedialnego Audacious
License:	GPL v3+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-general-playlist-manager
Playlist Manager Plugin for Audacious media player.

%description -n audacious-general-playlist-manager -l pl.UTF-8
Wtyczka zarządzania playlistą odtwarzac zamultimedialnego Audacious.

%package -n audacious-general-playlist-manager-qt
Summary:	Audacious media player - playlist-manager-qt plugin
Summary(pl.UTF-8):	Wtyczka playlist-manager-qt dla odtwarzacza multimedialnego Audacious
License:	GPL v3+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-playlist-manager-qt
Playlist Manager Plugin for Audacious media player. For QT interface.

%description -n audacious-general-playlist-manager-qt -l pl.UTF-8
Wtyczka zarządzania playlistą odtwarzac zamultimedialnego Audacious.
Dla interfejsu QT.

%package -n audacious-general-qthotkey
Summary:	Audacious media player - qthotkey plugin
Summary(pl.UTF-8):	Wtyczka qthotkey dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-qthotkey
Global Hotkey plugin for Audacious media player. It allows to control
the player with global key combinations or multimedia keys. For QT
interface.

%description -n audacious-general-qthotkey -l pl.UTF-8
Wtyczka Global Hotkey dla odtwarzacza multimedialnego Audacious.
Pozwala na sterowanie odtwarzaczem przy użyciu globalnych kombinacji
klawiszy lub klawiszy multimedialnych. Dla interfejsu QT.

%package -n audacious-general-scrobbler
Summary:	Audacious media player - scrobbler plugin
Summary(pl.UTF-8):	Wtyczka scrobbler dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	curl-libs%{?_isa} >= 7.9.7
Obsoletes:	audacious-general-audioscrobbler < 1.4
Obsoletes:	bmp-general-audioscrobbler < 1
Obsoletes:	bmp-general-scrobbler < 1

%description -n audacious-general-scrobbler
Scrobbler plugin for Audacious media player.

%description -n audacious-general-scrobbler -l pl.UTF-8
Wtyczka scrobbler dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-search-tool
Summary:	Audacious media player - search tool plugin
Summary(pl.UTF-8):	Wtyczka wyszukiwania dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-general-search-tool
Song search tool plugin for Audacious media player.

%description -n audacious-general-search-tool -l pl.UTF-8
Wtyczka wyszukiwania utworu dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-search-tool-qt
Summary:	Audacious media player - search tool plugin (QT version)
Summary(pl.UTF-8):	Wtyczka wyszukiwania dla odtwarzacza multimedialnego Audacious (wersja dla QT)
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-search-tool-qt
Song search tool plugin for Audacious media player. (QT version)

%description -n audacious-general-search-tool-qt -l pl.UTF-8
Wtyczka wyszukiwania utworu dla odtwarzacza multimedialnego Audacious.
Wersja dla interfejsu QT.

%package -n audacious-general-skins
Summary:	Audacious media player - skins plugin
Summary(pl.UTF-8):	Wtyczka skins dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-general-skins-data
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-general-skins
Skins plugin for Audacious media player.

%description -n audacious-general-skins -l pl.UTF-8
Wtyczka skórek dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-skins-data
Summary:	Audacious media player - skins themes
Summary(pl.UTF-8):	Pliki skórek dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious = %{audver}
BuildArch:	noarch

%description -n audacious-general-skins-data
Skins themes for Audacious media player.

%description -n audacious-general-skins-data -l pl.UTF-8
Pliki skórek dla odtwarzacza multimedialnego Audacious

%package -n audacious-general-skins-qt
Summary:	Audacious media player - skins plugin for QT interface
Summary(pl.UTF-8):	Wtyczka obsługi skórek dla odtwarzacza multimedialnego Audacious. Interfejs QT.
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-general-skins-data = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-skins-qt
Skins plugin for Audacious media player. For QT interface.

%description -n audacious-general-skins-qt -l pl.UTF-8
Wtyczka skórek dla odtwarzacza multimedialnego Audaciou dla interfejsu
QT.

%package -n audacious-general-song-change
Summary:	Audacious media player - song change plugin
Summary(pl.UTF-8):	Wtyczka zmiany utworu dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-general-song-change
Song change plugin for Audacious media player.

%description -n audacious-general-song-change -l pl.UTF-8
Wtyczka zmiany utworu dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-song-info-qt
Summary:	Audacious media player - song info plugin
Summary(pl.UTF-8):	Wtyczka informacji o utworze dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-song-info-qt
Song info plugin for Audacious media player.

%description -n audacious-general-song-info-qt -l pl.UTF-8
Wtyczka informacji o utworze dla odtwarzacza multimedialnego Audacious

%package -n audacious-general-statusicon
Summary:	Audacious media player - status icon plugin
Summary(pl.UTF-8):	Wtyczka ikonki statusu dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}
Obsoletes:	bmp-status-docklet < 1

%description -n audacious-general-statusicon
Status icon plugin for Audacious media player.

%description -n audacious-general-statusicon -l pl.UTF-8
Wtyczka ikonki statusu dla odtwarzacza multimedialnego Audacious.

%package -n audacious-general-statusicon-qt
Summary:	Audacious media player - status icon plugin
Summary(pl.UTF-8):	Wtyczka ikonki statusu dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-general-statusicon-qt
Status icon plugin for Audacious media player. For QT interface.

%description -n audacious-general-statusicon-qt -l pl.UTF-8
Wtyczka ikonki statusu dla odtwarzacza multimedialnego Audacious. Dla
interfejsu QT.

%package -n audacious-general-streamtuner
Summary:	Audacious media player - stream tuner plugin
Summary(pl.UTF-8):	Wtyczka tunera strumieni dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	bmp-status-docklet < 1

%description -n audacious-general-streamtuner
Stream tuner plugin for Audacious media player.

%description -n audacious-general-streamtuner -l pl.UTF-8
Wtyczka tunera strumieni dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-aac
Summary:	Audacious media player - AAC input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików AAC dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	faad2%{?_isa} >= 2

%description -n audacious-input-aac
AAC input plugin for Audacious media player.

%description -n audacious-input-aac -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do odtwarzania
plików AAC.

%package -n audacious-input-adplug
Summary:	Audacious media player - Adplug input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików Adplug dla odtwarzacza multimedialnego Audacious
License:	LGPL v2.1+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libbinio%{?_isa} >= 1.4

%description -n audacious-input-adplug
Adplug input plugin for Audacious media player.

%description -n audacious-input-adplug -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do odtwarzania
plików Adplug.

%package -n audacious-input-amidi
Summary:	Audacious media player - midi input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików midi dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	alsa-lib%{?_isa} >= 1.0
Requires:	audacious%{?_isa} = %{audver}
Requires:	fluidsynth%{?_isa} >= 2.0.0

%description -n audacious-input-amidi
ALSA midi input plugin for Audacious media player.

%description -n audacious-input-amidi -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do obsługi plików
midi poprzez ALSA.

%package -n audacious-input-cdaudio-ng
Summary:	Audacious media player - cdaudio-ng input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa cdaudio-ng dla odtwarzacza multimedialnego Audacious
License:	GPL v3
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libcddb%{?_isa} >= 1.2.1
Requires:	libcdio%{?_isa} >= 0.90
Requires:	libcdio-paranoia%{?_isa} >= 0.90
Obsoletes:	audacious-input-cdaudio < 1.4
Obsoletes:	beep-media-player-input-cdaudio < 1
Obsoletes:	bmp-input-cdaudio < 1

%description -n audacious-input-cdaudio-ng
CD Digital Audio input plugin for Audacious media player.

%description -n audacious-input-cdaudio-ng -l pl.UTF-8
Wtyczka wejściowa odtwarzacza multimedialnego Audacious pozwalająca na
odtwarzanie płyt CD Digital Audio.

%package -n audacious-input-console
Summary:	Audacious media player - console input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików konsolowych odtwarzacza multimedialnego Audacious
License:	LGPL v2.1+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-input-console
Console Video Game Music (from 1980s, early 1990s) input plugin for
Audacious media player. It supports formats like AY, GBS, GYM, HES,
KSS, NSF/NSFE, SAP, SPC, VGM/VGZ.

%description -n audacious-input-console -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious pozwalająca na
odtwarzanie plików z muzyką do obsługi plików muzycznych z konsol do
gier z lat 1980 i wczesnych 1990. Obsługuje formaty takie jak AY, GBS,
GYM, HES, KSS, NSF/NSFE, SAP, SPC, VGM/VGZ.

%package -n audacious-input-ffaudio
Summary:	Audacious media player - ffaudio input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa ffaudio dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	ffmpeg-libs%{?_isa} >= 4.2
Obsoletes:	audacious-input-mpc < 1.4
Obsoletes:	audacious-input-mplayer < 1.4
Obsoletes:	audacious-input-musepack < 2.3
Obsoletes:	bmp-input-mpc < 1
Obsoletes:	bmp-input-mplayer < 1
Obsoletes:	bmp-input-musepack < 1

%description -n audacious-input-ffaudio
FFaudio input plugin for Audacious media player.

%description -n audacious-input-ffaudio -l pl.UTF-8
Wtyczka wejściowa ffaudio dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-flacng
Summary:	Audacious media player - FLAC input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików FLAC dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	flac%{?_isa} >= 1.2.1
Obsoletes:	audacious-input-flac < 1.4

%description -n audacious-input-flacng
FLAC input plugin for Audacious media player.

%description -n audacious-input-flacng -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do obsługi plików
FLAC.

%package -n audacious-input-metronom
Summary:	Audacious media player - metronom input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa metronom dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-input-metronom
Metronom (tact generator) input plugin for Audacious media player.

%description -n audacious-input-metronom -l pl.UTF-8
Wtyczka wejściowa metronom dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-madplug
Summary:	Audacious media player - madplug input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa madplug dla odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libmpg123%{?_isa} >= 1.12
Obsoletes:	audacious-input-mpg123 < 1.3
Obsoletes:	beep-media-player-input-mpg123 < 1
Obsoletes:	bmp-input-mpg123 < 1

%description -n audacious-input-madplug
MPEG Audio Plugin for Audacious media player.

%description -n audacious-input-madplug -l pl.UTF-8
Wtyczka wejściowa madplug dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-modplug
Summary:	Audacious media player - modplug input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa modplug dla odtwarzacza multimedialnego Audacious
License:	Public Domain
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	audacious-input-mikmod < 0.1.2

%description -n audacious-input-modplug
modplug input plugin for Audacious media player.

%description -n audacious-input-modplug -l pl.UTF-8
Wtyczka wejściowa modplug dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-openmpt
Summary:	Audacious media player - openmpt input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa openmpt dla odtwarzacza multimedialnego Audacious
License:	Public Domain
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libopenmpt%{?_isa} >= 0.3

%description -n audacious-input-openmpt
openmpt input plugin for Audacious media player.

%description -n audacious-input-openmpt -l pl.UTF-8
Wtyczka wejściowa openmpt dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-opus
Summary:	Audacious media player - opus input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa opus dla odtwarzacza multimedialnego Audacious
License:	Public Domain
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	opusfile%{?_isa} >= 0.4

%description -n audacious-input-opus
opus input plugin for Audacious media player.

%description -n audacious-input-opus -l pl.UTF-8
Wtyczka wejściowa opus dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-psf2
Summary:	Audacious media player - psf2 input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa psf2 dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Provides:	audacious-input-sexypsf
Obsoletes:	audacious-input-sexypsf < 2.1

%description -n audacious-input-psf2
psf2 input plugin for Audacious media player.

%description -n audacious-input-psf2 -l pl.UTF-8
Wtyczka wejściowa psf2 dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-sid
Summary:	Audacious media player - SID input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa SID dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libsidplayfp%{?_isa} >= 2.1

%description -n audacious-input-sid
SID input plugin for Audacious media player.

%description -n audacious-input-sid -l pl.UTF-8
Wtyczka wejściowa SID dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-sndfile
Summary:	Audacious media player - sndfile input plugin that uses libsndfile to read files
Summary(pl.UTF-8):	Wtyczka wejściowa sndfile dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libsndfile%{?_isa} >= 0.19
Obsoletes:	audacious-input-wav < 1.5
Obsoletes:	beep-media-player-input-wav < 1
Obsoletes:	bmp-input-wav < 1

%description -n audacious-input-sndfile
sndfile is an input plugin for Audacious. Using sndfile extends the
capabilities of Audacious to open and play any file which can be
opened and read by libsndfile, including WAV, AIFF, AU, and SVX files
and many compressed version of these file formats.

%description -n audacious-input-sndfile -l pl.UTF-8
sndfile to wtyczka wejściowa dla Audacious-a. Jej użycie rozszerza
możliwości Audaciousa o otwieranie i odtwarzanie dowolnych plików,
które można otworzyć i odczytać przy pomocy biblioteki libsndfile, w
tym WAV, AIFF, AU i SVX oraz wiele skompresowanych wersji tych
formatów.

%package -n audacious-input-tonegen
Summary:	Audacious media player - tonegen input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa tonegen dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-input-tonegen
Input plugin to generate sound of given frequency for Audacious media
player.

%description -n audacious-input-tonegen -l pl.UTF-8
Wtyczka do generowania dźwięków o danej częstotliwości dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-input-vorbis
Summary:	Audacious media player - Vorbis input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa Vorbis dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libogg%{?_isa} >= 2:1.0
Requires:	libvorbis%{?_isa} >= 1:1.0
Obsoletes:	beep-media-player-input-vorbis < 1
Obsoletes:	bmp-input-vorbis < 1

%description -n audacious-input-vorbis
Vorbis input plugin for Audacious media player.

%description -n audacious-input-vorbis -l pl.UTF-8
Wtyczka wejściowa Vorbis dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-vtx
Summary:	Audacious media player - vtx input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa vtx dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-input-vtx
vtx input plugin for Audacious media player.

%description -n audacious-input-vtx -l pl.UTF-8
Wtyczka wejściowa vtx dla odtwarzacza multimedialnego Audacious.

%package -n audacious-input-wavpack
Summary:	Audacious media player - WavPack input plugin
Summary(pl.UTF-8):	Wtyczka wejściowa WavPack dla odtwarzacza multimedialnego Audacious
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	wavpack-libs%{?_isa} >= 4.31

%description -n audacious-input-wavpack
WavPack input plugin for Audacious media player.

%description -n audacious-input-wavpack -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do obsługi plików
skompresowanych w formacie WavPack.

%package -n audacious-input-xsf
Summary:	Audacious media player - xsf input plugin
Summary(pl.UTF-8):	Wtyczka do odtwarzania plików xsf dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-input-xsf
xsf input plugin for Audacious media player.

%description -n audacious-input-xsf -l pl.UTF-8
Wtyczka dla odtwarzacza multimedialnego Audacious do obsługi plików
xsf.

%package -n audacious-output-alsa
Summary:	Audacious media player - ALSA output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa ALSA dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	alsa-lib%{?_isa} >= 1.0.16
Requires:	audacious%{?_isa} = %{audver}
Provides:	audacious-output-plugin
Obsoletes:	audacious-output-ALSA < 0.1.1-1
Obsoletes:	audacious-output-oss < 3.3
Obsoletes:	beep-media-player-output-ALSA < 1
Obsoletes:	beep-media-player-output-OSS < 1
Obsoletes:	bmp-output-ALSA < 1
Obsoletes:	bmp-output-OSS < 1

%description -n audacious-output-alsa
Output ALSA plugin for Audacious media player.

%description -n audacious-output-alsa -l pl.UTF-8
Wtyczka wyjściowa ALSA dla odtwarzacza multimedialnego Audacious.

%package -n audacious-output-file
Summary:	Audacious media player - file-writer output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa zapisu do pliku dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	flac%{?_isa} >= 1.1.3
Provides:	audacious-output-plugin
Obsoletes:	bmp-output-oggre < 1

%description -n audacious-output-file
Output file-writer plugin for Audacious media player.

%description -n audacious-output-file -l pl.UTF-8
Wtyczka wyjściowa zapisu do pliku dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-output-jack
Summary:	Audacious media player - JACK output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa JACK dla odtwarzacza multimedialnego Audacious
License:	LGPL v2.1+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
%if %{with jack1}
Requires:	jack-audio-connection-kit-libs%{?_isa} >= 0.120.1
%else
Requires:	jack-audio-connection-kit-libs%{?_isa} >= 1.9.7
%endif
Provides:	audacious-output-plugin

%description -n audacious-output-jack
Output JACK plugin for Audacious media player.

%description -n audacious-output-jack -l pl.UTF-8
Wtyczka wyjściowa JACK dla odtwarzacza multimedialnego Audacious.

%package -n audacious-output-oss4
Summary:	Audacious media player - oss4 output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa oss4 dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Provides:	audacious-output-plugin

%description -n audacious-output-oss4
Oss4 output plugin for Audacious media player.

%description -n audacious-output-oss4 -l pl.UTF-8
Wtyczka wyjściowa oss4 dla odtwarzacza multimedialnego Audacious.

%package -n audacious-output-pipewire
Summary:	Audacious media player - pipewire output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa pipewire dla odtwarzacza multimedialnego Audacious
License:	Public Domain
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	pipewire-libs%{?_isa} >= 0.3.33
Provides:	audacious-output-plugin

%description -n audacious-output-pipewire
Pipewire output plugin for Audacious media player.

%description -n audacious-output-pipewire -l pl.UTF-8
Wtyczka wyjściowa pipewire dla odtwarzacza multimedialnego Audacious.

%package -n audacious-output-pulseaudio
Summary:	Audacious media player - PulseAudio output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa PulseAudio dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	pulseaudio-libs%{?_isa} >= 0.9.11
Provides:	audacious-output-plugin
Provides:	audacious-output-pulse_audio
Obsoletes:	audacious-output-arts < 2.1
Obsoletes:	audacious-output-esd < 2.3-3
Obsoletes:	audacious-output-pulse_audio < 2.1-4
Obsoletes:	beep-media-player-output-esd < 1
Obsoletes:	bmp-output-arts < 1
Obsoletes:	bmp-output-esd < 1

%description -n audacious-output-pulseaudio
PulseAudio output plugin for Audacious media player.

%description -n audacious-output-pulseaudio -l pl.UTF-8
Wtyczka wyjściowa PulseAudio dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-output-qtaudio
Summary:	Audacious media player - qtaudio output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa qtaudio dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Provides:	audacious-output-plugin

%description -n audacious-output-qtaudio
QtMultimedia Audio Output Plugin for Audacious.

%description -n audacious-output-qtaudio -l pl.UTF-8
Wtyczka wyjściowaQtMultimedia Audio dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-output-sdlout
Summary:	Audacious media player - sdlout output plugin
Summary(pl.UTF-8):	Wtyczka wyjściowa sdlout dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	SDL3%{?_isa} >= 3.2.0
Requires:	audacious%{?_isa} = %{audver}
Provides:	audacious-output-plugin

%description -n audacious-output-sdlout
SDL output plugin for Audacious media player.

%description -n audacious-output-sdlout -l pl.UTF-8
Wtyczka wyjściowa SDL dla odtwarzacza multimedialnego Audacious.

%package -n audacious-plugins-gtk
Summary:	Audacious media player - GTK plugins (metapackage)
Summary(pl.UTF-8):	Wtyczki GTK dla odtwarzacza multimedialnego Audacious (metapakiet)
Group:		X11/Applications/Sound
Requires:	audacious-effect-ladspa = %{version}-%{release}
Requires:	audacious-general-albumart = %{version}-%{release}
Requires:	audacious-general-delete-files = %{version}-%{release}
Requires:	audacious-general-delete-files = %{version}-%{release}
Requires:	audacious-general-filebrowser = %{version}-%{release}
Requires:	audacious-general-gtkui = %{version}-%{release}
Requires:	audacious-general-hotkey = %{version}-%{release}
Requires:	audacious-general-lyrics-gtk = %{version}-%{release}
Requires:	audacious-general-notify = %{version}-%{release}
Requires:	audacious-general-playback-history = %{version}-%{release}
Requires:	audacious-general-playlist-manager = %{version}-%{release}
Requires:	audacious-general-search-tool = %{version}-%{release}
Requires:	audacious-general-skins = %{version}-%{release}
Requires:	audacious-general-statusicon = %{version}-%{release}
Requires:	audacious-plugins = %{version}-%{release}
Requires:	audacious-visualization-blur-scope = %{version}-%{release}
Requires:	audacious-visualization-cairo-spectrum = %{version}-%{release}
Requires:	audacious-visualization-gl-spectrum = %{version}-%{release}
Requires:	audacious-visualization-vumeter = %{version}-%{release}
BuildArch:	noarch

%description -n audacious-plugins-gtk
GTK interface plugins for Audacious media player (metapackage).

%description -n audacious-plugins-gtk -l pl.UTF-8
Wtyczki dla odtwarzacza multimedialnego Audacious działające z
intefejsem GTK (metapakiet)

%package -n audacious-plugins-qt
Summary:	Audacious media player - QT plugins (metapackage)
Summary(pl.UTF-8):	Wtyczki QT dla odtwarzacza multimedialnego Audacious (metapakiet)
Group:		X11/Applications/Sound
Requires:	audacious-general-albumart-qt = %{version}-%{release}
Requires:	audacious-general-delete-files = %{version}-%{release}
Requires:	audacious-general-filebrowser-qt = %{version}-%{release}
Requires:	audacious-general-lyrics-qt = %{version}-%{release}
Requires:	audacious-general-notify = %{version}-%{release}
Requires:	audacious-general-playback-history-qt = %{version}-%{release}
Requires:	audacious-general-playlist-manager-qt = %{version}-%{release}
Requires:	audacious-general-qthotkey = %{version}-%{release}
Requires:	audacious-general-qtui = %{version}-%{release}
Requires:	audacious-general-search-tool-qt = %{version}-%{release}
Requires:	audacious-general-skins-qt = %{version}-%{release}
Requires:	audacious-general-song-info-qt = %{version}-%{release}
Requires:	audacious-general-statusicon-qt = %{version}-%{release}
Requires:	audacious-general-streamtuner = %{version}-%{release}
Requires:	audacious-output-qtaudio = %{version}-%{release}
Requires:	audacious-plugins = %{version}-%{release}
Requires:	audacious-visualization-blur-scope-qt = %{version}-%{release}
Requires:	audacious-visualization-gl-spectrum-qt = %{version}-%{release}
Requires:	audacious-visualization-qt-spectrum = %{version}-%{release}
Requires:	audacious-visualization-vumeter-qt = %{version}-%{release}
BuildArch:	noarch

%description -n audacious-plugins-qt
QT interface plugins for Audacious media player (metapackage).

%description -n audacious-plugins-qt -l pl.UTF-8
Wtyczki dla odtwarzacza multimedialnego Audacious działające z
intefejsem QT (metapakiet)

%package -n audacious-transport-gio
Summary:	Audacious media player - gio transport plugin
Summary(pl.UTF-8):	Wtyczka transportu gio dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	glib2%{?_isa} >= 1:2.22
Provides:	audacious-transport-stdio
Obsoletes:	audacious-transport-smb < 3.3
Obsoletes:	audacious-transport-stdio < 2.1

%description -n audacious-transport-gio
GIO transport plugin for Audacious media player.

%description -n audacious-transport-gio -l pl.UTF-8
Wtyczka transportu GIO dla odtwarzacza multimedialnego Audacious.

%package -n audacious-transport-mms
Summary:	Audacious media player - MMS transport plugin
Summary(pl.UTF-8):	Wtyczka transportu MMS dla odtwarzacza multimedialnego Audacious
License:	BSD
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	libmms%{?_isa} >= 0.3

%description -n audacious-transport-mms
This Audacious plugin adds support for mms:// streams.

%description -n audacious-transport-mms -l pl.UTF-8
Ta wtyczka odtwarzacza Audacious dodaje obsługę strumieni mms://.

%package -n audacious-transport-neon
Summary:	Audacious media player - neon transport plugin
Summary(pl.UTF-8):	Wtyczka transportu neon dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	neon%{?_isa} >= 0.27

%description -n audacious-transport-neon
Neon HTTP/HTTPS transport plugin for Audacious media player.

%description -n audacious-transport-neon -l pl.UTF-8
Wtyczka transportu neon (HTTP/HTTPS) dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-visualization-blur-scope
Summary:	Audacious media player - Blur scope visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji Blur scope dla odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	bmp-visualization-blursk < 1

%description -n audacious-visualization-blur-scope
Blur scope visualization plugin for Audacious media player.

%description -n audacious-visualization-blur-scope -l pl.UTF-8
Wtyczka wizualizacji Blur scope dla odtwarzacza multimedialnego
Audacious.

%package -n audacious-visualization-blur-scope-qt
Summary:	Audacious media player - Blur scope visualization plugin for QT interface
Summary(pl.UTF-8):	Wtyczka wizualizacji Blur scope dla odtwarzacza multimedialnego Audacious dla interfejsu QT
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Obsoletes:	bmp-visualization-blursk < 1

%description -n audacious-visualization-blur-scope-qt
Blur scope visualization plugin for Audacious media player for QT
interface

%description -n audacious-visualization-blur-scope-qt -l pl.UTF-8
Wtyczka wizualizacji Blur scope dla odtwarzacza multimedialnego dla
interfejsu QT Audacious.

%package -n audacious-visualization-cairo-spectrum
Summary:	Audacious media player - cairo-spectrum visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji cairo-spectrum odtwarzacza multimedialnego Audacious
License:	MIT
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-visualization-cairo-spectrum
Cairo spectrum analyzer visualization plugin for Audacious media
player.

%description -n audacious-visualization-cairo-spectrum -l pl.UTF-8
Oparta na Cairo wtyczka wizualizacji analizująca widmo dla odtwarzacza
multimedialnego Audacious.

%package -n audacious-visualization-gl-spectrum
Summary:	Audacious media player - gl-spectrum visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji gl-spectrum odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}

%description -n audacious-visualization-gl-spectrum
OpenGL spectrum analyzer visualization plugin for Audacious media
player.

%description -n audacious-visualization-gl-spectrum -l pl.UTF-8
Oparta na OpenGL wtyczka wizualizacji analizująca widmo dla
odtwarzacza multimedialnego Audacious.

%package -n audacious-visualization-gl-spectrum-qt
Summary:	Audacious media player - gl-spectrum-qt visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji gl-spectrum-qt odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-visualization-gl-spectrum-qt
OpenGL spectrum analyzer visualization plugin for Audacious media
player. For QT interface

%description -n audacious-visualization-gl-spectrum-qt -l pl.UTF-8
Oparta na OpenGL wtyczka wizualizacji analizująca widmo dla
odtwarzacza multimedialnego Audacious. Dla interfejsu QT.

%package -n audacious-visualization-qt-spectrum
Summary:	Audacious media player - qt-spectrum visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji qt-spectrum odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-visualization-qt-spectrum
Spectrum analyzer visualization plugin for Audacious media player. For
QT interface

%description -n audacious-visualization-qt-spectrum -l pl.UTF-8
Wtyczka wizualizacji analizująca widmo dla odtwarzacza multimedialnego
Audacious. Dla interfejsu QT.

%package -n audacious-visualization-vumeter
Summary:	Audacious media player - vumeter visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji vumeter odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-gtk%{?_isa} = %{audver}

%description -n audacious-visualization-vumeter
VU meter visualization plugin for Audacious media player. For GTK
interface

%description -n audacious-visualization-vumeter -l pl.UTF-8
Wskaźnik wysterowania dla odtwarzacza multimedialnego Audacious dla
interfejsu GTK.

%package -n audacious-visualization-vumeter-qt
Summary:	Audacious media player - vumeter-qt visualization plugin
Summary(pl.UTF-8):	Wtyczka wizualizacji vumeter-qt odtwarzacza multimedialnego Audacious
License:	GPL v2+
Group:		X11/Applications/Sound
Requires:	audacious%{?_isa} = %{audver}
Requires:	audacious-libs-qt%{?_isa} = %{audver}

%description -n audacious-visualization-vumeter-qt
VU meter visualization plugin for Audacious media player. For QT
interface

%description -n audacious-visualization-vumeter-qt -l pl.UTF-8
Wskaźnik wysterowania dla odtwarzacza multimedialnego Audacious dla
interfejsu QT.

%prep
%setup -q

while read file no; do
	head -n "$no" "$file" > $(dirname "$file")/LICENSE
done <<EOF
src/adplug/adplug-xmms.cc 18
src/albumart/albumart.cc 19
src/albumart-qt/albumart.cc 19
src/alsa/alsa.cc 18
src/amidiplug/amidi-plug.cc 20
src/ampache/ampache.cc 7
src/aosd/aosd.cc 20
src/asx3/asx3.cc 19
src/asx/asx.cc 19
src/audpl/audpl.cc 18
src/background_music/background_music.cc 18
src/blur_scope/blur_scope.cc 25
src/blur_scope-qt/blur_scope.cc 26
src/bitcrusher/bitcrusher.cc 19
src/bs2b/plugin.cc 21
src/cairo-spectrum/cairo-spectrum.cc 19
src/cdaudio/cdaudio-ng.cc 20
src/cd-menu-items/cd-menu-items.cc 18
src/compressor/compressor.cc 18
src/coreaudio/coreaudio.cc 23
src/crossfade/crossfade.cc 18
src/crystalizer/crystalizer.cc 19
src/cue/cue.cc 18
src/delete-files/delete-files.cc 19
src/ffaudio/ffaudio-core.cc 19
src/filebrowser/filebrowser.cc 21
src/filebrowser-qt/filebrowser-qt.cc 21
src/filewriter/convert.cc 22
src/flac/metadata.cc 21
src/gio/gio.cc 18
src/glspectrum/gl-spectrum.cc 23
src/gtkui/ui_gtk.cc 18
src/hotkey/plugin.cc 36
src/jack/jack-ng.cc 21
src/ladspa/plugin.cc 18
src/lirc/lirc.cc 28
src/lyrics-gtk/lyrics-gtk.cc 21
src/lyrics-qt/lyrics-qt.cc 20
src/m3u/m3u.cc 19
src/metronom/metronom.cc 18
src/mixer/mixer.cc 18
src/mms/mms.cc 18
src/modplug/plugin_main.cc 8
src/mpg123/mpg123.cc 20
src/mpris2/plugin.cc 18
src/neon/neon.cc 19
src/notify/notify.cc 20
src/openmpt/mpt.cc 25
src/opus/opus.cc 18
src/oss4/oss.cc 21
src/pipewire/pipewire.cc 21
src/playback-history/playback-history.cc 20
src/playback-history-qt/playback-history.cc 18
src/playlist-manager/playlist-manager.cc 19
src/playlist-manager-qt/playlist-manager-qt.cc 19
src/pls/pls.cc 21
src/psf/plugin.cc 26
src/pulse/pulse_audio.cc 22
src/qtaudio/qtaudio.cc 23
src/qtglspectrum/gl-spectrum.cc 24
src/qthotkey/plugin.cc 38
src/qt-spectrum/qt-spectrum.cc 20
src/qtui/qtui.cc 19
src/resample/resample.cc 18
src/scrobbler2/scrobbler.cc 9
src/sdlout/sdlout.cc 18
src/search-tool-qt/search-tool-qt.cc 18
src/search-tool/search-tool.cc 18
src/sid/xmms-sid.cc 23
src/silence-removal/silence-removal.cc 19
src/sndfile/plugin.cc 20
src/sndio/sndio.cc 19
src/songchange/song_change.cc 5
src/song-info-qt/song-info.cc 19
src/soxr/sox-resampler.cc 22
src/speedpitch/speed-pitch.cc 19
src/statusicon-qt/statusicon.cc 19
src/statusicon/statusicon.cc 20
src/streamtuner/streamtuner.cc 10
src/tonegen/tonegen.cc 18
src/voice_removal/voice_removal.cc 19
src/vorbis/vorbis.cc 27
src/vtx/vtx.cc 20
src/vumeter/vumeter.cc 21
src/vumeter-qt/vumeter_qt.cc 20
src/waveout/waveout.cc 19
src/xsf/plugin.cc 25
src/xspf/xspf.cc 22
EOF

%build
%meson \
	%{!?with_bs2b:--Dbs2b=false} \
	-Dstreamtuner=true

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

install -d $RPM_BUILD_ROOT%{_desktopdir}
install -p %{SOURCE1} $RPM_BUILD_ROOT%{_desktopdir}
install -p %{SOURCE2} $RPM_BUILD_ROOT%{_desktopdir}
%{__mv} $RPM_BUILD_ROOT%{_localedir}/fa{_IR,}
%{__mv} $RPM_BUILD_ROOT%{_localedir}/id{_ID,}
%{__mv} $RPM_BUILD_ROOT%{_localedir}/ml{_IN,}
%{__mv} $RPM_BUILD_ROOT%{_localedir}/pt{_PT,}
# outdated version of sr
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/sr_RS

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post -n audacious-general-gtkui
%update_desktop_database_post

%postun -n audacious-general-gtkui
%update_desktop_database_postun

%post -n audacious-general-qtui
%update_desktop_database_post

%postun -n audacious-general-qtui
%update_desktop_database_postun

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc COPYING

%files -n audacious-container-asx
%defattr(644,root,root,755)
%doc src/asx/LICENSE
%{_libdir}/audacious/Container/asx.so
%{_libdir}/audacious/Container/asx3.so

%files -n audacious-container-cuesheet
%defattr(644,root,root,755)
%doc src/cue/LICENSE
%{_libdir}/audacious/Container/cue.so

%files -n audacious-container-m3u
%defattr(644,root,root,755)
%doc src/m3u/LICENSE
%{_libdir}/audacious/Container/m3u.so

%files -n audacious-container-pl
%defattr(644,root,root,755)
%doc src/audpl/LICENSE
%{_libdir}/audacious/Container/audpl.so

%files -n audacious-container-pls
%defattr(644,root,root,755)
%doc src/pls/LICENSE
%{_libdir}/audacious/Container/pls.so

%files -n audacious-container-xspf
%defattr(644,root,root,755)
%doc src/xspf/LICENSE
%{_libdir}/audacious/Container/xspf.so

%files -n audacious-effect-audiocompress
%defattr(644,root,root,755)
%doc src/compressor/LICENSE
%{_libdir}/audacious/Effect/compressor.so

%files -n audacious-effect-background-music
%defattr(644,root,root,755)
%doc src/background_music/LICENSE
%{_libdir}/audacious/Effect/background_music.so

%files -n audacious-effect-bitcrusher
%defattr(644,root,root,755)
%doc src/bitcrusher/LICENSE
%{_libdir}/audacious/Effect/bitcrusher.so

%if %{with bs2b}
%files -n audacious-effect-bs2b
%defattr(644,root,root,755)
%doc src/bs2b/LICENSE
%{_libdir}/audacious/Effect/bs2b.so
%endif

%files -n audacious-effect-crossfade
%defattr(644,root,root,755)
%doc src/crossfade/LICENSE
%{_libdir}/audacious/Effect/crossfade.so

%files -n audacious-effect-crystalizer
%defattr(644,root,root,755)
%doc src/crystalizer/LICENSE
%{_libdir}/audacious/Effect/crystalizer.so

%files -n audacious-effect-echo
%defattr(644,root,root,755)
%{_libdir}/audacious/Effect/echo.so

%files -n audacious-effect-ladspa
%defattr(644,root,root,755)
%doc src/ladspa/LICENSE
%{_libdir}/audacious/Effect/ladspa.so

%files -n audacious-effect-mixer
%defattr(644,root,root,755)
%doc src/mixer/LICENSE
%{_libdir}/audacious/Effect/mixer.so

%files -n audacious-effect-resample
%defattr(644,root,root,755)
%doc src/resample/LICENSE
%{_libdir}/audacious/Effect/resample.so

%files -n audacious-effect-silence-removal
%defattr(644,root,root,755)
%doc src/silence-removal/LICENSE
%{_libdir}/audacious/Effect/silence-removal.so

%files -n audacious-effect-sox-resampler
%defattr(644,root,root,755)
%doc src/soxr/LICENSE
%{_libdir}/audacious/Effect/sox-resampler.so

%files -n audacious-effect-speed-pitch
%defattr(644,root,root,755)
%doc src/speedpitch/LICENSE
%{_libdir}/audacious/Effect/speed-pitch.so

%files -n audacious-effect-stereo
%defattr(644,root,root,755)
%{_libdir}/audacious/Effect/stereo.so

%files -n audacious-effect-voice_removal
%defattr(644,root,root,755)
%doc src/voice_removal/LICENSE
%{_libdir}/audacious/Effect/voice_removal.so

%files -n audacious-general-albumart
%defattr(644,root,root,755)
%doc src/albumart/LICENSE
%{_libdir}/audacious/General/albumart.so

%files -n audacious-general-albumart-qt
%defattr(644,root,root,755)
%doc src/albumart-qt/LICENSE
%{_libdir}/audacious/General/albumart-qt.so

%files -n audacious-general-ampache
%defattr(644,root,root,755)
%doc src/ampache/LICENSE
%{_libdir}/audacious/General/ampache.so

%files -n audacious-general-aosd
%defattr(644,root,root,755)
%doc src/aosd/LICENSE
%{_libdir}/audacious/General/aosd.so

%files -n audacious-general-cd-menu-items
%defattr(644,root,root,755)
%doc src/cd-menu-items/LICENSE
%{_libdir}/audacious/General/cd-menu-items.so

%files -n audacious-general-delete-files
%defattr(644,root,root,755)
%doc src/delete-files/LICENSE
%{_libdir}/audacious/General/delete-files.so

%files -n audacious-general-filebrowser
%defattr(644,root,root,755)
%doc src/filebrowser/LICENSE
%{_libdir}/audacious/General/filebrowser.so

%files -n audacious-general-filebrowser-qt
%defattr(644,root,root,755)
%doc src/filebrowser-qt/LICENSE
%{_libdir}/audacious/General/filebrowser-qt.so

%files -n audacious-general-gtkui
%defattr(644,root,root,755)
%doc src/gtkui/LICENSE
%{_libdir}/audacious/General/gtkui.so
%{_desktopdir}/audacious-gtk.desktop

%files -n audacious-general-hotkey
%defattr(644,root,root,755)
%doc src/hotkey/LICENSE
%{_libdir}/audacious/General/hotkey.so

%files -n audacious-general-lirc
%defattr(644,root,root,755)
%doc src/lirc/LICENSE
%{_libdir}/audacious/General/lirc.so

%files -n audacious-general-lyrics-gtk
%defattr(644,root,root,755)
%doc src/lyrics-gtk/LICENSE
%{_libdir}/audacious/General/lyrics-gtk.so

%files -n audacious-general-lyrics-qt
%defattr(644,root,root,755)
%doc src/lyrics-qt/LICENSE
%{_libdir}/audacious/General/lyrics-qt.so

%files -n audacious-general-mpris2
%defattr(644,root,root,755)
%doc src/mpris2/LICENSE
%{_libdir}/audacious/General/mpris2.so

%files -n audacious-general-notify
%defattr(644,root,root,755)
%doc src/notify/LICENSE
%{_libdir}/audacious/General/notify.so

%files -n audacious-general-playback-history
%defattr(644,root,root,755)
%doc src/playback-history/LICENSE
%{_libdir}/audacious/General/playback-history.so

%files -n audacious-general-playback-history-qt
%defattr(644,root,root,755)
%doc src/playback-history-qt/LICENSE
%{_libdir}/audacious/General/playback-history-qt.so

%files -n audacious-general-playlist-manager
%defattr(644,root,root,755)
%doc src/playlist-manager/LICENSE
%{_libdir}/audacious/General/playlist-manager.so

%files -n audacious-general-playlist-manager-qt
%defattr(644,root,root,755)
%doc src/playlist-manager-qt/LICENSE
%{_libdir}/audacious/General/playlist-manager-qt.so

%files -n audacious-general-qthotkey
%defattr(644,root,root,755)
%doc src/qthotkey/LICENSE
%{_libdir}/audacious/General/qthotkey.so

%files -n audacious-general-qtui
%defattr(644,root,root,755)
%doc src/qtui/LICENSE
%{_libdir}/audacious/General/qtui.so
%{_desktopdir}/audacious.desktop

%files -n audacious-general-scrobbler
%defattr(644,root,root,755)
%doc src/scrobbler2/LICENSE
%{_libdir}/audacious/General/scrobbler.so

%files -n audacious-general-search-tool
%defattr(644,root,root,755)
%doc src/search-tool/LICENSE
%{_libdir}/audacious/General/search-tool.so

%files -n audacious-general-search-tool-qt
%defattr(644,root,root,755)
%doc src/search-tool-qt/LICENSE
%{_libdir}/audacious/General/search-tool-qt.so

%files -n audacious-general-skins
%defattr(644,root,root,755)
%{_libdir}/audacious/General/skins.so

%files -n audacious-general-skins-data
%defattr(644,root,root,755)
%{_datadir}/audacious/Skins

%files -n audacious-general-skins-qt
%defattr(644,root,root,755)
%{_libdir}/audacious/General/skins-qt.so

%files -n audacious-general-song-change
%defattr(644,root,root,755)
%doc src/songchange/LICENSE
%{_libdir}/audacious/General/song_change.so

%files -n audacious-general-song-info-qt
%defattr(644,root,root,755)
%doc src/song-info-qt/LICENSE
%{_libdir}/audacious/General/song-info-qt.so

%files -n audacious-general-statusicon
%defattr(644,root,root,755)
%doc src/statusicon/LICENSE
%{_libdir}/audacious/General/statusicon.so

%files -n audacious-general-statusicon-qt
%defattr(644,root,root,755)
%doc src/statusicon-qt/LICENSE
%{_libdir}/audacious/General/statusicon-qt.so

%files -n audacious-general-streamtuner
%defattr(644,root,root,755)
%doc src/streamtuner/LICENSE
%{_libdir}/audacious/General/streamtuner.so

%files -n audacious-input-aac
%defattr(644,root,root,755)
%{_libdir}/audacious/Input/aac-raw.so

%files -n audacious-input-adplug
%defattr(644,root,root,755)
%doc src/adplug/LICENSE
%{_libdir}/audacious/Input/adplug.so

%files -n audacious-input-amidi
%defattr(644,root,root,755)
%doc src/amidiplug/LICENSE
%{_libdir}/audacious/Input/amidi-plug.so

%files -n audacious-input-cdaudio-ng
%defattr(644,root,root,755)
%doc src/cdaudio/LICENSE
%{_libdir}/audacious/Input/cdaudio-ng.so

%files -n audacious-input-console
%defattr(644,root,root,755)
%doc src/console/gme_{design,notes,readme}.txt src/console/{notes,readme}.txt
%{_libdir}/audacious/Input/console.so

%files -n audacious-input-ffaudio
%defattr(644,root,root,755)
%doc src/ffaudio/{LICENSE,TODO}
%{_libdir}/audacious/Input/ffaudio.so

%files -n audacious-input-flacng
%defattr(644,root,root,755)
%doc src/flac/LICENSE
%{_libdir}/audacious/Input/flacng.so

%files -n audacious-input-madplug
%defattr(644,root,root,755)
%doc src/mpg123/LICENSE
%{_libdir}/audacious/Input/madplug.so

%files -n audacious-input-metronom
%defattr(644,root,root,755)
%doc src/metronom/LICENSE
%{_libdir}/audacious/Input/metronom.so

%files -n audacious-input-modplug
%defattr(644,root,root,755)
%{_libdir}/audacious/Input/modplug.so

%files -n audacious-input-openmpt
%defattr(644,root,root,755)
%doc src/openmpt/LICENSE
%{_libdir}/audacious/Input/openmpt.so

%files -n audacious-input-opus
%defattr(644,root,root,755)
%doc src/opus/LICENSE
%{_libdir}/audacious/Input/opus.so

%files -n audacious-input-psf2
%defattr(644,root,root,755)
%doc src/psf/LICENSE
%{_libdir}/audacious/Input/psf2.so

%files -n audacious-input-sid
%defattr(644,root,root,755)
%doc src/sid/LICENSE
%{_libdir}/audacious/Input/sid.so

%files -n audacious-input-sndfile
%defattr(644,root,root,755)
%doc src/sndfile/LICENSE
%{_libdir}/audacious/Input/sndfile.so

%files -n audacious-input-tonegen
%defattr(644,root,root,755)
%doc src/tonegen/LICENSE
%{_libdir}/audacious/Input/tonegen.so

%files -n audacious-input-vorbis
%defattr(644,root,root,755)
%doc src/vorbis/LICENSE
%{_libdir}/audacious/Input/vorbis.so

%files -n audacious-input-vtx
%defattr(644,root,root,755)
%doc src/vtx/LICENSE
%{_libdir}/audacious/Input/vtx.so

%files -n audacious-input-wavpack
%defattr(644,root,root,755)
%{_libdir}/audacious/Input/wavpack.so

%files -n audacious-input-xsf
%defattr(644,root,root,755)
%doc src/xsf/LICENSE
%{_libdir}/audacious/Input/xsf.so

%files -n audacious-output-alsa
%defattr(644,root,root,755)
%doc src/alsa/LICENSE
%{_libdir}/audacious/Output/alsa.so

%files -n audacious-output-file
%defattr(644,root,root,755)
%doc src/filewriter/LICENSE
%{_libdir}/audacious/Output/filewriter.so

%files -n audacious-output-jack
%defattr(644,root,root,755)
%doc src/jack/LICENSE
%{_libdir}/audacious/Output/jack-ng.so

%files -n audacious-output-oss4
%defattr(644,root,root,755)
%doc src/oss4/LICENSE
%{_libdir}/audacious/Output/oss4.so

%files -n audacious-output-pipewire
%defattr(644,root,root,755)
%doc src/pipewire/LICENSE
%{_libdir}/audacious/Output/pipewire.so

%files -n audacious-output-pulseaudio
%defattr(644,root,root,755)
%doc src/pulse/LICENSE
%{_libdir}/audacious/Output/pulse_audio.so

%files -n audacious-output-qtaudio
%defattr(644,root,root,755)
%doc src/qtaudio/LICENSE
%{_libdir}/audacious/Output/qtaudio.so

%files -n audacious-output-sdlout
%defattr(644,root,root,755)
%doc src/sdlout/LICENSE
%{_libdir}/audacious/Output/sdlout.so

%files -n audacious-plugins-gtk
%defattr(644,root,root,755)

%files -n audacious-plugins-qt
%defattr(644,root,root,755)

%files -n audacious-transport-gio
%defattr(644,root,root,755)
%doc src/gio/LICENSE
%{_libdir}/audacious/Transport/gio.so

%files -n audacious-transport-mms
%defattr(644,root,root,755)
%doc src/mms/LICENSE
%{_libdir}/audacious/Transport/mms.so

%files -n audacious-transport-neon
%defattr(644,root,root,755)
%doc src/neon/LICENSE
%{_libdir}/audacious/Transport/neon.so

%files -n audacious-visualization-blur-scope
%defattr(644,root,root,755)
%doc src/blur_scope/LICENSE
%{_libdir}/audacious/Visualization/blur_scope.so

%files -n audacious-visualization-blur-scope-qt
%defattr(644,root,root,755)
%doc src/blur_scope-qt/LICENSE
%{_libdir}/audacious/Visualization/blur_scope-qt.so

%files -n audacious-visualization-cairo-spectrum
%defattr(644,root,root,755)
%doc src/cairo-spectrum/LICENSE
%{_libdir}/audacious/Visualization/cairo-spectrum.so

%files -n audacious-visualization-gl-spectrum
%defattr(644,root,root,755)
%doc src/glspectrum/LICENSE
%{_libdir}/audacious/Visualization/gl-spectrum.so

%files -n audacious-visualization-gl-spectrum-qt
%defattr(644,root,root,755)
%doc src/qtglspectrum/LICENSE
%{_libdir}/audacious/Visualization/gl-spectrum-qt.so

%files -n audacious-visualization-qt-spectrum
%defattr(644,root,root,755)
%doc src/qt-spectrum/LICENSE
%{_libdir}/audacious/Visualization/qt-spectrum.so

%files -n audacious-visualization-vumeter
%defattr(644,root,root,755)
%doc src/vumeter/LICENSE
%{_libdir}/audacious/Visualization/vumeter.so

%files -n audacious-visualization-vumeter-qt
%defattr(644,root,root,755)
%doc src/vumeter-qt/LICENSE
%{_libdir}/audacious/Visualization/vumeter-qt.so

