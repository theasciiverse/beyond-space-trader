#!/bin/sh
# Builds Beyond Space Trader for the Asciiverse catalog.
#   asciiverse/build.sh jar      out/beyond-space-trader.jar, the same for every
#                                platform. Needs a JDK (17 or newer) and Maven.
#   asciiverse/build.sh stage    stage/: the launcher, the jar, the ship art and
#                                a small Java runtime for the machine this runs
#                                on. Needs a JDK 21 or newer (jlink) and the
#                                jar; on Windows also clang, for the launcher.
#   asciiverse/build.sh small    stage-java/: the same without the runtime, for
#                                Linux and macOS with a Java 17 or newer of
#                                their own. Needs only the jar.
set -eu
cd "$(dirname "$0")/.."
id=beyond-space-trader

build_jar() {
  mvn -q -B -DskipTests -Dexec.skip=true package
  mkdir -p out
  cp BeyondSpaceTraderJava/target/$id-0.1.0-SNAPSHOT.jar out/$id.jar
  ls -l out/$id.jar
}

copy_common() {
  mkdir -p "$1/lib"
  cp out/$id.jar "$1/lib/"
  cp -R ships "$1/lib/ships"
  cp LICENSE NOTICE README.md PATCHES.md asciiverse/THIRD-PARTY.md "$1/"
  # the credits are a part of upstream's notes on the sounds
  { echo "# Sound credits"; sed '1,/^## Credits and licences/d' docs/developer/sounds.md; } \
    > "$1/SOUND-CREDITS.md"
}

build_stage() {
  rm -rf stage && copy_common stage
  # upstream's list, and jdk.unsupported: Lanterna learns about a new window
  # size through sun.misc.Signal
  "${JAVA_HOME:+$JAVA_HOME/bin/}jlink" \
    --add-modules java.base,java.desktop,java.logging,jdk.unsupported \
    --strip-debug --no-man-pages --no-header-files --compress zip-6 \
    --output stage/lib/runtime
  case $(uname -s) in
    MINGW* | MSYS*)  # the C library linked in: nothing to install
      clang -O2 -Wall -D_CRT_SECURE_NO_WARNINGS -fms-runtime-lib=static \
        -o stage/$id.exe asciiverse/$id.c ;;
    *) cp asciiverse/$id.sh stage/$id && chmod 755 stage/$id ;;
  esac
  # a class archive halves the startup; without it everything still works
  stage/lib/runtime/bin/java -Xshare:dump >/dev/null 2>&1 || true
  du -sh stage stage/lib/runtime
}

build_small() {
  rm -rf stage-java && copy_common stage-java
  cp asciiverse/$id-java.sh stage-java/$id && chmod 755 stage-java/$id
  # its copy has no paragraph about a runtime
  awk 'BEGIN { RS = ""; ORS = "\n\n" } !/^`lib\/runtime`/' \
    asciiverse/THIRD-PARTY.md | sed '$d' > stage-java/THIRD-PARTY.md
  du -sh stage-java
}

"build_$1"
