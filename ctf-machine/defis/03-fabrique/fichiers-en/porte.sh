#!/bin/sh
vu=$(cd atelier 2> /dev/null && find . -name plan.txt -type f -size 0)
boite="31 156 22 133 58 136 14 181 30 135 9 154 27 134 50 180 50 159 21 214 48 179 66 167 80 203 86 129 77"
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
	echo 'Not yet. Read the task again.'
	exit 1
	;;
esac
