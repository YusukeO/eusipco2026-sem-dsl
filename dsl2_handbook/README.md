# NetDSL-L2 ハンドブック（3パターン合成データ付き）

このドキュメントと付属ファイルを読めば、誰でも

- **NetDSL-L2（高級配線 DSL）**
- **NetDSL-L1（配線パターン DSL）**
- **PixelDSL-L0（ピクセルレベル DSL）**

という **3 段階の DSL を理解し、L2 → L1 → L0 → 画像** のパイプラインを
再現できることを目標にしています。

ここでは、実際の MIIC 正常画像（閾値 96 で 2値化したもの）8 枚を参考に、

1. 元の 2値画像（`images/test_normal_*_thr96.png`）
2. その画像に「なるべく似せる」ために設計した **L2 プログラム**（`dsl/samples/*_l2.dsl`）
3. L2 を **機械的に** L1 に lower したコード（`*_l1.dsl`）
4. さらに L1 を L0 に lower したコード（`*_l0.dsl`）
5. L0 コードを実行して描いた画像（`images/sample_*_rendered.png`）

をすべて収録しています。

> ⚠️ 重要  
> - L2/L1/L0 から描画した画像は、元の 2値画像に **できるだけ似せる努力** をしていますが、  
>   数学的に完全一致（誤差 0）にはしていません。  
> - MIIC 画像はノイズや細かい構造を含むため、実際の用途でも
>   「完全再現」ではなく「構造をよく近似する DSL」を目指す前提で読んでください。

---

## 0. フォルダ構成

```text
dsl2_handbook/
  README.md                    # このファイル
  images/
    test_normal_00039_thr96.png        # 元 MIIC 2値画像（縦ストライプ）
    test_normal_00041_thr96.png        # 元 MIIC 2値画像（マンハッタン）
    test_normal_00056_thr96.png        # 元 MIIC 2値画像（横線）
    test_normal_00057_thr96.png        # 元 MIIC 2値画像（縦ストライプ）
    test_normal_00091_thr96.png        # 元 MIIC 2値画像（マンハッタン）
    test_normal_00389_thr96.png        # 元 MIIC 2値画像（マンハッタン）
    test_normal_00713_thr96.png        # 元 MIIC 2値画像（マンハッタン）
    test_normal_00989_thr96.png        # 元 MIIC 2値画像（縦ストライプ）
    sample_00039_rendered.png          # DSL から描画した画像
    sample_00041_rendered.png
    ...
  dsl/
    samples/
      sample_00039_l2.dsl              # L2 コード
      sample_00039_l1.dsl              # L1 コード
      sample_00039_l0.dsl              # L0 コード
      ...
```

---

## 1. 共通の前提：座標系と画素

### 1.1 座標系

- 左上が `(0, 0)`
- `x` は右向きに増加、`y` は下向きに増加
- `CANVAS W H` のあとに描くピクセルの有効範囲は `0 <= x < W`, `0 <= y < H`

すべてのサンプルで `W = H = 256` を使用しています。

### 1.2 画像の扱い

- 画像は 2値（黒=0, 白=255）として扱います
- Python では `PIL.Image` の `"L"`（グレースケール）モードで扱い、`0` / `255` の値だけを使います

---

## 2. PixelDSL-L0（最終描画レベル）

L0 は **もっとも単純な DSL** で、図形プリミティブは次の 3 つだけです。

```text
CANVAS W H        # キャンバスのサイズを指定
RECT   x y w h    # 矩形（塗りつぶし、白）
CIRCLE x y r      # 円（塗りつぶし、白）
```

### 2.1 RECT の意味

```text
RECT x y w h
```

- 左上の画素が `(x, y)`
- 幅 `w`, 高さ `h` の **塗りつぶし矩形** を描きます
- 覆う画素の集合は `x <= px < x + w`, `y <= py < y + h`

### 2.2 CIRCLE の意味

```text
CIRCLE cx cy r
```

- 中心 `(cx, cy)`、半径 `r` の塗りつぶし円です
- VIA（丸い接続点）を表現するために使用します

---

## 3. NetDSL-L1（配線パターン DSL）

L1 は、「配線パターン」を書きやすくするための中間レベル DSL です。

### 3.1 線幅状態 `SETW`

```text
SETW w
```

- 以降のストライプ系コマンドの線幅を `w` ピクセルに設定します

### 3.2 ストライプと配列

```text
HSTRIPE x0 x1 y        # 水平ストライプ
VSTRIPE x y0 y1        # 垂直ストライプ
HSTRIPE_ARRAY y0 n pitch x0 length   # 水平ストライプ配列
VSTRIPE_ARRAY x0 n pitch y0 length   # 垂直ストライプ配列
```

### 3.3 マンハッタン配線 `WIRE`

```text
WIRE x0 y0 d1 s1 [d2 s2 ... dk sk]
# d_i ∈ {H, V}, s_i は符号付き整数
```

- 始点 `(x0, y0)` から H（水平）/V（垂直）方向に進むセグメントを順に描きます

### 3.4 端だけ太い `DOGBONE_H / DOGBONE_V`

```text
DOGBONE_H x0 x1 y
DOGBONE_V x y0 y1
```

- 配線の端だけを太くするためのコマンドです

### 3.5 VIA

```text
VIA x y r
```

- L0 の `CIRCLE x y r` に 1:1 で展開されます

---

## 4. NetDSL-L2（高級配線 DSL）

L2 は、L1 よりもさらに高級な DSL で、**端太（dogbone）の情報を配線コマンドに内包** しています。

### 4.1 WIRE2 コマンド

```text
WIRE2 x0 y0 base_w  cap_s_len cap_s_w  cap_e_len cap_e_w  セグメント列
```

| パラメータ | 説明 |
|-----------|------|
| `x0, y0` | 始点座標 |
| `base_w` | 基本の線幅（ピクセル） |
| `cap_s_len` | 始点側端太の長さ（0 なら端太なし） |
| `cap_s_w` | 始点側端太の幅 |
| `cap_e_len` | 終点側端太の長さ（0 なら端太なし） |
| `cap_e_w` | 終点側端太の幅 |
| セグメント列 | `H 長さ` または `V 長さ` の連続 |

### 4.2 VIA コマンド

```text
VIA x y r
```

- L1 と同じく、丸い接続点を表現します

### 4.3 HBUS2 コマンド（オプション）

```text
HBUS2 y0 n pitch x0 length base_w
```

- 等間隔の水平線配列を一度に生成するマクロです

---

## 5. 3 つの回路パターン

本データセットでは、以下の 3 種類のパターンを扱います。

### 5.1 縦ストライプメイン（Vertical Stripe）

#### 概要

- 画像を **縦方向に 12 分割**
- 各領域に「縦線」または「点」を配置
- 縦線は途中で終わることがあり、その場合は **端太（dogbone）** が付く

#### パラメータ

| パラメータ | 値 | 説明 |
|-----------|-----|------|
| `base_w` | 10〜11px | 基本線幅 |
| `cap_w` | 14〜16px | 端太の幅（base_w × 1.5） |
| `cap_len` | 30〜44px | 端太の長さ（base_w × 3〜4） |
| `dot_radius` | 6〜8px | 点の半径 |

#### L2 コード例（sample_00039）

```dsl
CANVAS 256 256
# 縦線（途中終了・端太付き）
WIRE2 36 0 10  0 0  30 14  V 100
WIRE2 36 140 10  30 14  0 0  V 116

# 通過線（端太なし）
WIRE2 54 0 10  0 0  0 0  V 256

# 点
VIA 165 75 6
VIA 165 95 6
```

### 5.2 横線だけ（Horizontal Line）

#### 概要

- 画像を **横方向に 11 分割**
- 各帯域に水平線を引く（または引かない）
- **画面端から端まで続く**ため、端太は付かない

#### パラメータ

| パラメータ | 値 | 説明 |
|-----------|-----|------|
| `line_width` | 10〜14px | 線幅 |
| `n_bands` | 9〜11 | 帯域数 |
| `p_no_line` | 0.1〜0.2 | 線なしの確率 |

#### L2 コード例（sample_00056）

```dsl
CANVAS 256 256
WIRE2 0 20 14  0 0  0 0  H 256
WIRE2 0 50 14  0 0  0 0  H 256
WIRE2 0 80 14  0 0  0 0  H 256
WIRE2 0 110 14  0 0  0 0  H 256
...
```

### 5.3 マンハッタン（Manhattan）

#### 概要

- 画像を **横方向に 16 レーン** に分割
- 各レーンに水平線を引き、一部は **縦方向に折れ曲がる**
- 交差を回避しながら一筆書き的な配線を生成

#### パラメータ

| パラメータ | 値 | 説明 |
|-----------|-----|------|
| `base_width` | 8px | 基本線幅 |
| `cap_width` | 12px | 端太の幅 |
| `cap_length` | 20〜24px | 端太の長さ |
| `p_bend` | 2/3 | 折れ曲がる確率 |

#### L2 コード例（sample_00041）

```dsl
CANVAS 256 256
# 水平のみ
WIRE2 0 12 8  0 0  0 0  H 256

# 折れ曲がり（H→V→H）
WIRE2 0 60 8  0 0  20 12  H 60 V 16 H 80

# 途中で終わる（端太付き）
WIRE2 0 84 8  0 0  20 12  H 60
```

---

## 6. L2 → L1 → L0 変換

### 6.1 L2 → L1 変換規則

`WIRE2` は以下のように L1 に展開されます：

1. **本体配線**: `SETW base_w` + `WIRE x0 y0 セグメント列`
2. **始点側端太**: `cap_s_len > 0` なら `SETW cap_s_w` + `DOGBONE_H/V`
3. **終点側端太**: `cap_e_len > 0` なら `SETW cap_e_w` + `DOGBONE_H/V`

#### 変換例

L2:
```dsl
WIRE2 0 60 8  0 0  20 12  H 80 V 16
```

L1:
```dsl
SETW 8
WIRE 0 60 H 80 V 16
SETW 12
DOGBONE_V 80 76 96
```

### 6.2 L1 → L0 変換規則

| L1 コマンド | L0 展開 |
|------------|--------|
| `HSTRIPE x0 x1 y` | `RECT x_min y_top width current_width` |
| `VSTRIPE x y0 y1` | `RECT x_left y_min current_width height` |
| `WIRE x0 y0 ...` | 各セグメントを RECT に展開 |
| `DOGBONE_H/V` | HSTRIPE/VSTRIPE と同様に RECT に展開 |
| `VIA x y r` | `CIRCLE x y r` |

### 6.3 コード長の比較

同じ画像を表現するのに必要なコード行数：

| サンプル | パターン | L2 行数 | L1 行数 | L0 行数 | 圧縮率 |
|---------|---------|--------|--------|--------|--------|
| 00039 | 縦ストライプ | 27 | 39 | 22 | L2 は L1 の 69% |
| 00041 | マンハッタン | 28 | 61 | 38 | L2 は L1 の 46% |
| 00056 | 横線 | 11 | 19 | 10 | L2 は L1 の 58% |
| 00057 | 縦ストライプ | 26 | 48 | 28 | L2 は L1 の 54% |
| 00091 | マンハッタン | 24 | 53 | 33 | L2 は L1 の 45% |

L2 は L1 に比べて **40〜70% のコード量** で同じ構造を表現できます。

---

## 7. 画像と DSL の対応表

以下の表は、実際にこのフォルダに含まれるファイルを参照しています。

| ID | パターン | 元画像 (MIIC, thr96) | L2 コード | L1 コード | L0 コード | DSL 実行結果 |
|----|---------|---------------------|----------|----------|----------|-------------|
| 00039 | 縦ストライプ | ![](images/test_normal_00039_thr96.png) | [sample_00039_l2.dsl](dsl/samples/sample_00039_l2.dsl) | [sample_00039_l1.dsl](dsl/samples/sample_00039_l1.dsl) | [sample_00039_l0.dsl](dsl/samples/sample_00039_l0.dsl) | ![](images/sample_00039_rendered.png) |
| 00041 | マンハッタン | ![](images/test_normal_00041_thr96.png) | [sample_00041_l2.dsl](dsl/samples/sample_00041_l2.dsl) | [sample_00041_l1.dsl](dsl/samples/sample_00041_l1.dsl) | [sample_00041_l0.dsl](dsl/samples/sample_00041_l0.dsl) | ![](images/sample_00041_rendered.png) |
| 00056 | 横線 | ![](images/test_normal_00056_thr96.png) | [sample_00056_l2.dsl](dsl/samples/sample_00056_l2.dsl) | [sample_00056_l1.dsl](dsl/samples/sample_00056_l1.dsl) | [sample_00056_l0.dsl](dsl/samples/sample_00056_l0.dsl) | ![](images/sample_00056_rendered.png) |
| 00057 | 縦ストライプ | ![](images/test_normal_00057_thr96.png) | [sample_00057_l2.dsl](dsl/samples/sample_00057_l2.dsl) | [sample_00057_l1.dsl](dsl/samples/sample_00057_l1.dsl) | [sample_00057_l0.dsl](dsl/samples/sample_00057_l0.dsl) | ![](images/sample_00057_rendered.png) |
| 00091 | マンハッタン | ![](images/test_normal_00091_thr96.png) | [sample_00091_l2.dsl](dsl/samples/sample_00091_l2.dsl) | [sample_00091_l1.dsl](dsl/samples/sample_00091_l1.dsl) | [sample_00091_l0.dsl](dsl/samples/sample_00091_l0.dsl) | ![](images/sample_00091_rendered.png) |
| 00389 | マンハッタン | ![](images/test_normal_00389_thr96.png) | [sample_00389_l2.dsl](dsl/samples/sample_00389_l2.dsl) | [sample_00389_l1.dsl](dsl/samples/sample_00389_l1.dsl) | [sample_00389_l0.dsl](dsl/samples/sample_00389_l0.dsl) | ![](images/sample_00389_rendered.png) |
| 00713 | マンハッタン | ![](images/test_normal_00713_thr96.png) | [sample_00713_l2.dsl](dsl/samples/sample_00713_l2.dsl) | [sample_00713_l1.dsl](dsl/samples/sample_00713_l1.dsl) | [sample_00713_l0.dsl](dsl/samples/sample_00713_l0.dsl) | ![](images/sample_00713_rendered.png) |
| 00989 | 縦ストライプ | ![](images/test_normal_00989_thr96.png) | [sample_00989_l2.dsl](dsl/samples/sample_00989_l2.dsl) | [sample_00989_l1.dsl](dsl/samples/sample_00989_l1.dsl) | [sample_00989_l0.dsl](dsl/samples/sample_00989_l0.dsl) | ![](images/sample_00989_rendered.png) |

- 各行の L1/L0 コードは **必ず対応する L2 コードから機械的に生成** しています
- つまり、サンプルはすべて **L2 → L1 → L0 → 画像** という 1 本のルートで作られています

---

## 8. Python 実装例

### 8.1 L0 ランタイム

```python
from PIL import Image, ImageDraw

def render_program_L0(source: str) -> Image.Image:
    """PixelDSL-L0 を 2値画像にレンダリング"""
    lines = [l.strip() for l in source.splitlines() if l.strip() and not l.startswith("#")]
    
    canvas_w = canvas_h = None
    rects, circles = [], []
    
    for line in lines:
        toks = line.split()
        op = toks[0].upper()
        
        if op == "CANVAS":
            canvas_w, canvas_h = int(toks[1]), int(toks[2])
        elif op == "RECT":
            x, y, w, h = map(int, toks[1:5])
            rects.append((x, y, w, h))
        elif op == "CIRCLE":
            cx, cy, r = map(int, toks[1:4])
            circles.append((cx, cy, r))
    
    img = Image.new("L", (canvas_w, canvas_h), 0)
    draw = ImageDraw.Draw(img)
    
    for x, y, w, h in rects:
        draw.rectangle((x, y, x + w - 1, y + h - 1), fill=255)
    for cx, cy, r in circles:
        draw.ellipse((cx - r, cy - r, cx + r - 1, cy + r - 1), fill=255)
    
    return img
```

### 8.2 L2 → L1 → L0 パイプライン

```python
def render_from_l2(src_l2: str) -> Image.Image:
    """L2 から画像を生成"""
    src_l1 = translate_l2_to_l1(src_l2)
    src_l0 = lower_l1_to_l0(src_l1)
    return render_program_L0(src_l0)
```

---

## 9. ここまで読めばできること

1. **L0 ランタイムの実装**: CANVAS/RECT/CIRCLE をパースして画像を生成
2. **L1 → L0 lowering**: SETW と各コマンドを RECT/CIRCLE に展開
3. **L2 → L1 lowering**: WIRE2 を WIRE + DOGBONE に分解
4. **3 パターンの理解**: 縦ストライプ / 横線 / マンハッタン の構造を把握
5. **合成データの生成**: 確率的なパラメータ振りで訓練データを大量生成

---

## 10. 参考：最小実行スクリプト

```python
from pathlib import Path

# DSL ファイルを読み込んで画像を生成
root = Path("dsl2_handbook")

def render_sample(sample_id: str):
    l2_path = root / "dsl" / "samples" / f"sample_{sample_id}_l2.dsl"
    src_l2 = l2_path.read_text(encoding="utf-8")
    
    img = render_from_l2(src_l2)
    img.show()

if __name__ == "__main__":
    render_sample("00039")
```

---

以上が、NetDSL-L2 の完全な説明です。
