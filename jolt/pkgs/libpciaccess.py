from jolt import attributes, Parameter
from jolt.pkgs import compiler, meson, zlib
from jolt.plugins import git, meson
from jolt.tasks import TaskRegistry


@attributes.requires("requires_git")
@attributes.requires("requires_zlib")
@meson.requires()
@attributes.requires("requires_compiler")
class Libpciaccess(meson.Meson):
    name = "libpciaccess"
    version = Parameter("0.19.1", help="libpciaccess version.")
    requires_compiler = ["virtual/compiler/c"]
    requires_git = ["git:url=https://gitlab.freedesktop.org/xorg/lib/libpciaccess.git,rev=libpciaccess-{version}"]
    requires_zlib = ["virtual/zlib:pic=true"]
    srcdir = "{git[libpciaccess]}"


TaskRegistry.get().add_task_class(Libpciaccess)
