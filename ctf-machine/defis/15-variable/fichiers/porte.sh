#!/bin/sh
vu=$(sh -c 'printf %s "$SAISON"')
boite="230 101 239 124 195 113 247 76 231 92 210 65 192 93 244 29 157 48 193 99 231 111 158 122 157 0 135 91 150"
cle=$(sed '/^boite=/d' "$0"; printf '%s' "$vu")
mot=
i=0
for n in $boite; do
	i=$((i + 1))
	k=$(printf '%s %s' "$cle" "$i" | cksum | cut -d' ' -f1)
	mot=$mot$(printf "\\$(printf '%03o' $((n ^ k % 256)))")
done
case $mot in
flag_des_fous*) echo "$mot" ;;
*)
	echo "Pas encore. Les programmes lancés ici voient SAISON = [$vu]"
	exit 1
	;;
esac
