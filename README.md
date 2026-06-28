

このリポジトリは、ライトフィールドカメラのRAW画像を復元するためのプログラムです。
対象としているデータは、Stanford Lytro Light Field Archiveにあるデータとしています。
https://lightfields.stanford.edu/reflective.html

plenopticamを用い、python 3.8環境にて動作します。
（ほかのバージョンでの動作。3.12では動作しない。python3.6では動くはずだが未検証）

## how to use
### python3.8 venv
python 3.8環境を用意、ここでは依存関係を簡単にするため python3.8 venvを用いた環境構築を行った
```
python3.8 -m venv .venv
```


## install plenopticam

```
pip install plenopticam
```


## plenopticam GUI 
plenopticamには標準でGUIツールがついてきているので、起動できるか確認。
```
plenopticam -g
```