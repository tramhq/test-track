#!/bin/sh
# Makes one maintainer's folder for the inheritance trial.
#
#   sh trials/inheritance/kit/make-desk.sh ARM COPY APP REQUEST [GEMS]
#
# ARM is a, b or c. COPY is the folder to make, for example /home/user/inherit-desk/b1.
# APP is a folder holding the app as it is handed over, with no .git in it.
# REQUEST is the request file for the arm. GEMS, for arm c, is an installed gem folder to copy.
# It prints the commit of the copy and where the log of commands will be.
set -eu
arm=$1 copy=$2 app=$3 request=$4 gems=${5:-}
kit=$(cd "$(dirname "$0")" && pwd)
name=$(basename "$copy")
side=$(dirname "$copy")/kit/$name
test ! -e "$copy"
mkdir -p "$copy" "$side/bin"
case $arm in a|b) folder=board; commands="go" ;; c) folder=pins; commands="ruby bundle" ;; esac
cp -R "$app" "$copy/$folder"
# The request names the app. Arm c's app is called Pins.
if [ "$arm" = c ]; then sed 's/Board/Pins/g' "$request" > "$copy/request.md"; else cp "$request" "$copy/request.md"; fi
test ! -e "$copy/$folder/.git"
(
  cd "$copy/$folder"
  git init -q -b main .
  git config user.name "Maintainer" && git config user.email maintainer@example.test
  git config commit.gpgsign false
  git add -A && git commit -q -m "The app as handed over"
  git rev-list --count HEAD
  git rev-parse HEAD
)
if [ -n "$gems" ]; then cp -R "$gems" "$copy/gems"; fi
: > "$side/commands.log"
for command in $commands; do
  real=$(command -v "$command")
  sed -e "s#__LOG__#$side/commands.log#" -e "s#__REAL__#$real#" "$kit/shim.sh" > "$side/bin/$command"
  chmod +x "$side/bin/$command"
done
echo "copy $copy, app folder $folder, shims in $side/bin, log $side/commands.log"
