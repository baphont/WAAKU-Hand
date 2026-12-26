# WAAKU Hand · WAAKU 手寫體

[![WAAKU Hand Wide · 寬版、简体中文、日本語、한글](Wide.png)](https://waaku.jc-factory.net/)

**[JC.WAAKU 首頁 · Live preview](https://waaku.jc-factory.net/)**　·　[字體試打 · Type tester](https://waaku.jc-factory.net/fonts/)　·　[OFL 1.1](OFL.txt)

WAAKU 手寫體是 JC.WAAKU 製作的開源字型。「今」的短點接近水平，「林」的兩個木各自留出收筆空間。寬版保留舒展的字面，窄版適合卡片、標籤和字幕。歡迎在個人與商業作品中使用。

WAAKU Hand is a handwriting family by JC.WAAKU. The short stroke in 今 sits almost level, and the two halves of 林 have room to breathe. Choose Wide for an open rhythm or Narrow to fit more text on a line.

## 下載 · Downloads

**Regular 400 · v0.100 預覽版 · Preview**　[寬版主冊 TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandWide-Regular.ttf)　·　[窄版主冊 TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandNarrow-Regular.ttf)

日常使用先選一份主冊。安裝 TTF 後，在軟體搜尋 **WAAKU Hand Wide** 或 **WAAKU Hand Narrow**。主冊含繁簡中文、注音、英文、日文假名、11,172 個現代韓文音節、51 個韓文相容字母與常用符號。「𠮷」「𠮟」也在主冊。需要罕用漢字時，再加入同一寬度的擴充冊作為備援字型。

| 分冊 · Volume | 寬版 · Wide | 窄版 · Narrow | 非空格碼位 · Non-space code points |
| --- | --- | --- | ---: |
| [主冊 · Main](Coverage.csv) | [Wide TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandWide-Regular.ttf) | [Narrow TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandNarrow-Regular.ttf) | 42,578 |
| [擴充 B · ExtB](CoverageExtB.csv) | [ExtB Wide TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandExtBWide-Regular.ttf) | [ExtB Narrow TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandExtBNarrow-Regular.ttf) | 42,718 |
| [擴充 C 至 J · ExtCJ](CoverageExtCJ.csv) | [ExtCJ Wide TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandExtCJWide-Regular.ttf) | [ExtCJ Narrow TTF](https://github.com/baphont/WAAKU-Hand/raw/refs/heads/main/WAAKUHandExtCJNarrow-Regular.ttf) | 31,681 |

[![WAAKU Hand Narrow · 窄版中英日韓試排](Narrow.png)](https://waaku.jc-factory.net/)

Start with one main font for Traditional and Simplified Chinese, Bopomofo, English, Japanese and Korean. For rare characters, add the two matching extensions as fallback fonts. Each width covers 116,977 distinct non-space code points across three files, including 102,999 unified and compatibility ideographs. Shared Han characters have one default form. Some applications normalize compatibility characters.

把 [index.html](index.html) 與六份 TTF 放在一起，即可離線比較寬窄版。以下範例示範如何在網頁載入寬版，瀏覽器會依文字需要選用擴充冊。

```css
@font-face {
  font-family: "WAAKU Hand Wide";
  src: url("./WAAKUHandWide-Regular.ttf") format("truetype");
  font-weight: 400;
  font-display: swap;
}
@font-face {
  font-family: "WAAKU Hand ExtB Wide";
  src: url("./WAAKUHandExtBWide-Regular.ttf") format("truetype");
  font-display: swap;
}
@font-face {
  font-family: "WAAKU Hand ExtCJ Wide";
  src: url("./WAAKUHandExtCJWide-Regular.ttf") format("truetype");
  font-display: swap;
}
.note {
  font-family: "WAAKU Hand Wide", "WAAKU Hand ExtB Wide", "WAAKU Hand ExtCJ Wide", sans-serif;
  font-weight: 400;
}
```

```html
<p class="note" lang="zh-Hant">林先生，今天辛苦了！</p>
<p class="note" lang="zh-Hans">明天见！</p>
<p class="note" lang="en">See you tomorrow.</p>
<p class="note" lang="ja">また明日。</p>
<p class="note" lang="ko">내일 만나요.</p>
```

## 從原始檔建置 · Build from source

原始資料已包含完整輪廓與排版表。使用 Python 3.11 以上版本，在此目錄安裝依賴後即可離線建置。六份 TTF 會輸出到 `build/`。

The editable masters contain the outlines and OpenType data for both widths. With the dependency installed, you can rebuild all six fonts offline.

```sh
python -m pip install -r requirements.txt
python build.py build
```

- [sources](sources/) contains layout and outline data for each font. The `.ttx.gz` file holds glyph order, Unicode mappings, metrics, names and layout. The compressed JSONL source stores one outline per line, including the named components used by Hangul syllables.
- [release.json](release.json) lists the version and SHA-256 hashes of the six fonts, license, specimens, character lists, source credits and offline tester.
- 要修改單一字型，請將對應的 TTX 和 JSONL 解壓到原目錄。擴充 B 的 JSONL 由兩段 XZ 組成，建置時會自動合併。[建置工具](build.py) 會優先讀取已解壓的檔案。調整字寬時一併更新 TTX 的 `hmtx`，並保留韓文合成字所用的元件。

```sh
python -c "import gzip, pathlib; [p.with_suffix('').write_bytes(gzip.decompress(p.read_bytes())) for p in pathlib.Path('sources').glob('WAAKUHandWide-Regular.*.gz') if not p.with_suffix('').exists()]"
python build.py build WAAKUHandWide-Regular
```

擴充 B 的輪廓可用以下方式解壓後逐字編輯。ExtB uses two XZ streams per width. Run this in Python to combine them for editing.

```python
from pathlib import Path
import lzma
import shutil

for first in Path("sources").glob("*ExtB*.jsonl.1.xz"):
    base = first.with_suffix("").with_suffix("")
    with base.open("xb") as output:
        for number in (1, 2):
            with lzma.open(f"{base}.{number}.xz") as part:
                shutil.copyfileobj(part, output)
```

## 授權與來源 · License and credits

字型採 [SIL Open Font License 1.1](OFL.txt)，可商用、嵌入、修改與再散布。請保留版權及授權文字，衍生字型須沿用 OFL，也請遵守保留名稱限制。字型本身不得單獨販售。

JC.WAAKU 繪製基準筆畫、拉丁字、假名、韓文字件與部分漢字、標點。漢字採用 [霞鶩文楷 TC](https://github.com/lxgw/LxgwWenkaiTC)、[霞鶩文楷](https://github.com/lxgw/LxgwWenKai)、[Klee One](https://github.com/fontworks-fonts/Klee)、[Noto Sans CJK](https://github.com/notofonts/noto-cjk) 及 [遍黑體](https://github.com/Fitzgerald-Porthmouth-Koenigsegg/Plangothic_Project) 的字形結構，經中心線抽取、筆路配對、筆壓與間距調整重繪。部分符號來自 Noto Sans、Noto Sans Math、Noto Sans Symbols、Noto Sans Symbols 2 和 Noto Sans CJK。每冊的 Coverage CSV 列出碼位和參照來源。[Upstream.txt](Upstream.txt) 列出參照檔的 SHA-256。

JC.WAAKU combined original strokes and computer-assisted lettering with forms derived from the OFL fonts listed above. Each volume has its own coverage and attribution table. Copyright notices and reserved font names are included in [OFL.txt](OFL.txt).

## 回報字形 · Report a glyph

這是第一個公開預覽版，尚未逐字完成目視校對。若發現缺字或字形異常，請在 [Issues](https://github.com/baphont/WAAKU-Hand/issues) 附上文字、寬窄版、分冊、語言、軟體名稱與截圖。請先遮掉個人資料。

Please include the text, width, volume, language, application and a screenshot when reporting a rendering issue. Remove personal information before posting.
