#!/bin/sh
vu=$(cd atelier 2> /dev/null && find . -name plan.txt -type f -size 0)
boite="200 75 193 82 237 95 217 98 201 68 202 89 216 69 241 119 241 92 214 21 243 112 129 100 147 8 149 66 142"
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
