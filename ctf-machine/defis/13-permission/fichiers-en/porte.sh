#!/bin/sh
vu=$(printf '%s %s' "$0" "$(ls -l "$0" | cut -c4)")
boite="16 147 25 138 53 135 1 186 17 221 83 192 65 220 102 249 26 194 73 128 30 137 31 142 20 255 10 160 23"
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
