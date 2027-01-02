# Image Buffer Examples

[![PayPalで開発を支援する](https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif)](https://paypal.me/okako1124)

Four Python examples compare RGB24 row stride, channel order, crop bounds and 10-bit sample alignment. Open the offline HTML file to inspect the results. Standard library only.

## バージョン・検証情報

| 項目 | 内容 |
|---|---|
| バージョン | v0.1.0（初回ソース固定版） |
| 基準 | [公開済みコードのコミット](https://github.com/okakousuke/image-buffer-examples/tree/6f5925b5488a8cd9d54f2cd7fb7d5a5a95a528d8) |
| 動作環境 | 閲覧はブラウザ、再生成はPython 3.10以降 |
| 再現・使い方 | 下記「まずは画像を見比べる／再生成とテスト」を参照 |
| 確認範囲 | 既存READMEに合成バイト列・同梱HTMLの一致確認の試験を記載 |
| 未確認・制約 | 実機カメラ・キャプチャ機器は未検証。 |
| ライセンス | [MIT License](LICENSE) |

このタグは公開済みソースを固定するものです。版固定時は README のみ更新し、コード・試験ファイルを変更していません。既存の確認記録と未確認事項を区別し、今回の版固定時に新規試験は実施していません。

## まずは画像を見比べる

ダウンロードした [comparison.html](comparison.html) をブラウザで開くと、同じ入力を二通りに読み取った結果が並びます。PythonをインストールしていないPCでも閲覧できます。GitHubのファイル画面ではHTMLのソースが表示されます。

| 見え方 | 試すこと | 関数 |
|---|---|---|
| 2行目以降の色が崩れる | 1行進む量を30バイトから32バイトに変える | `rows` |
| 左端が青くなる | 各画素の先頭を赤として読む | `rows` |
| 右端が1画素欠ける | 終了位置を7から8に変えて列7を含める | `crop` |
| 濃淡がすべて黒になる | 上位寄せされた値を6ビット右にずらす | `unpack10` |

## 画面例

同梱の `comparison.html`（合成バイト列）の表示です。

![合成バイト列の比較画面。30バイトずつ読むと色が崩れ、32バイトずつ読むと5色の縦帯になる。下段はBGRとRGBの解釈の違いで、左端が青と赤に分かれる。](docs/images/stride-and-channel-order.png)

![切り出し範囲 [2:7] は5画素、[2:8] は6画素になる比較。10ビット値は下位10ビットを読むと全面黒、上位10ビットを読むと16段階の濃淡になる。](docs/images/crop-and-10bit.png)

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
