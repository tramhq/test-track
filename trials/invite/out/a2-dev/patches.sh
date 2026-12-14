#!/bin/bash
# For copies C and D: does each of copy A's control patches apply to the new copy as it is, and is the patch
# saved for the new copy the same change? Run from the repository root. It writes only under the folder given
# as its first argument, which it makes anew, and reads the copies under the folder given as its second.
#   bash trials/invite/out/a2-dev/patches.sh /home/user/judge/scratch/a2/patches /home/user/judge/copies
set -u
work=$1; copies=$2; controls=$PWD/trials/invite/controls
rm -rf "$work"; mkdir -p "$work"
for copy in c d; do
  for patch in "$controls"/a/*.patch; do
    name=$(basename "$patch" .patch); saved=$controls/$copy/$name.patch
    cp -a "$copies/$copy/board" "$work/$copy-$name-as-a"; cp -a "$copies/$copy/board" "$work/$copy-$name-saved"
    if (cd "$work/$copy-$name-as-a" && patch -p1 --no-backup-if-mismatch -i "$patch") > "$work/$copy-$name-as-a.log" 2>&1
    then how=$(grep -E "offset|fuzz" "$work/$copy-$name-as-a.log" | sed 's/^Hunk #\([0-9]*\) succeeded at [0-9]* /hunk \1 /; s/\.$//' | paste -sd, - | sed 's/,/, /g')
         applied="copy A's patch applies: ${how:-no offset and no fuzz}"
    else applied="copy A's patch DOES NOT APPLY: $(grep -c FAILED "$work/$copy-$name-as-a.log" | sed 's/$/ lines say FAILED/')"
    fi
    (cd "$work/$copy-$name-saved" && patch -p1 --no-backup-if-mismatch -i "$saved") > "$work/$copy-$name-saved.log" 2>&1
    clean=$(grep -cE "offset|fuzz|FAILED" "$work/$copy-$name-saved.log")
    if cmp -s "$patch" "$saved"; then file="the saved patch is copy A's file, byte for byte"
    elif diff <(grep -E '^[+-]' "$patch" | grep -vE '^(\+\+\+|---)') <(grep -E '^[+-]' "$saved" | grep -vE '^(\+\+\+|---)') > /dev/null
    then file="the saved patch adds and removes the same lines, with its line numbers moved"
    else file="the saved patch adds or removes OTHER lines"
    fi
    if diff -r "$work/$copy-$name-as-a" "$work/$copy-$name-saved" > /dev/null; then tree="both make the same tree"; else tree="the two make DIFFERENT trees"; fi
    echo "copy $copy, $name: $applied. $file; it applies with $clean lines of offset, fuzz or failure; $tree"
  done
done
