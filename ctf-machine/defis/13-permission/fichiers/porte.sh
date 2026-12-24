#!/bin/sh
vu=$(printf '%s %s' "$0" "$(ls -l "$0" | cut -c4)")
boite="98 225 107 248 71 245 115 200 99 120 246 101 228 121 195 92 191 103 236 37 187 44 186 43 177 90 175 5 178"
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
	echo 'Pas encore. Relis la consigne.'
	exit 1
	;;
esac
