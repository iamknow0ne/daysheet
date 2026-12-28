#!/bin/zsh
# Takes in what was built elsewhere: Tools/dl/Cast/in/{code,parts}.tgz and <sheets>.tar.??
cd "$(dirname $0)/../.."; I=Tools/dl/Cast/in; T=Tools/dl/Cast/tex; P=Assets/DS/Resources/Cast/parts; mkdir -p $T $P
[ -f $I/code.tgz ] && tar xzf $I/code.tgz; [ -f $I/parts.tgz ] && tar xzf $I/parts.tgz -C $P
[ -f $I/parts.tgz.aa ] && { cat $I/parts.tgz.?? | tar xzf - -C $P; rm $I/parts.tgz.??; }
for g in $(ls $I | grep '\.tar\.aa$' | sed 's/\.tar\.aa//'); do cat $I/$g.tar.?? | tar xf - -C $T; done
rm -f $I/*; ls $T | wc -l; ls $P | wc -l
