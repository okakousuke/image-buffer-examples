# Image Buffer Examples

[![PayPalで開発を支援する](https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif)](https://paypal.me/okako1124)

Four Python examples compare RGB24 row stride, channel order, crop bounds and 10-bit sample alignment. Open the offline HTML file to inspect the results. Standard library only.

## まずは画像を見比べる

ダウンロードした [comparison.html](comparison.html) をブラウザで開くと、同じ入力を二通りに読み取った結果が並びます。PythonをインストールしていないPCでも閲覧できます。GitHubのファイル画面ではHTMLのソースが表示されます。

| 見え方 | 試すこと | 関数 |
|---|---|---|
| 2行目以降の色が崩れる | 1行進む量を30バイトから32バイトに変える | `rows` |
| 左端が青くなる | 各画素の先頭を赤として読む | `rows` |
| 右端が1画素欠ける | 終了位置を7から8に変えて列7を含める | `crop` |
| 濃淡がすべて黒になる | 上位寄せされた値を6ビット右にずらす | `unpack10` |

## 1行のどこまでが画素か

```text
offset    0                 27     30 31   32
          | RGB | ... | RGB | RGB | 00 00 | RGB | ...
          <----- 10 pixels ------>  pad     next row
          <---------- stride = 32 -------->
```

[pixels.py](pixels.py) の `rows` は、上から下に並ぶRGB24またはBGR24のバイト列を扱います。画素の先頭は `y * stride + x * 3` です。たとえば2行目の左端はオフセット32から始まります。

10ビットの例は独立したグレースケール画像です。1サンプルにつき16ビットの整数を使い、取り出した10ビットの上位8ビットを表示します。複数サンプルを詰める形式は対象外です。

## 再生成とテスト

Python 3.10以降を想定しています。ルートで実行してください。

```sh
python demo.py
python -m unittest -v
```

[demo.py](demo.py) が合成したバイト列から各画素の色を計算し、SVGを埋め込んだ `comparison.html` を上書きします。テストでは同梱HTMLとの一致も確認します。カメラやキャプチャ機器を使った実機検証は行っていません。

## 関連記事

- [画像の2行目がずれる？ 幅とストライドを分けて読む](https://qiita.com/okakousuke1124/items/467a6b5620cc30970aea)
- [非圧縮映像は1秒で何バイト？ RGB画像からデータ量を概算する](https://qiita.com/okakousuke1124/items/4e93cc29d2fa94821a74)

## ライセンス

[MIT License](LICENSE)
