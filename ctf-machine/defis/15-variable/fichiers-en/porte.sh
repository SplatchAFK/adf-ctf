#!/bin/sh
vu=$(sh -c 'printf %s "$SAISON"')
boite="19 144 26 137 54 132 2 185 18 19 157 14 143 18 187 82 210 127 142 44 168 32 209 53 210 79 200 20 217"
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
	echo "Not yet. The programs started here see SAISON = [$vu]"
	exit 1
	;;
esac
