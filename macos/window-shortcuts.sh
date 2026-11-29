#!/bin/bash
set -euo pipefail

# 英語表示のmacOSのウィンドウメニューに割り当てる。
# @はCommand、^はControl、$はShift、~はOption。
# フルスクリーンにはOptionを追加して最大化との重複を避ける。
defaults write -g NSUserKeyEquivalents -dict-add \
  'Left' '@^h' \
  'Bottom' '@^j' \
  'Top' '@^k' \
  'Right' '@^l' \
  'Fill' '@^f' \
  'Return to Previous Size' '@^r' \
  'Left & Right' '@^$h' \
  'Right & Left' '@^$l' \
  'Enter Full Screen' '@^~f' \
  'Exit Full Screen' '@^~f' \
  'Toggle Full Screen' '@^~f'

echo 'ウィンドウ操作のショートカットを登録しました。起動済みのアプリを終了して開き直してください。'
