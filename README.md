# 通玄真經｜卷一 道原・卷二 精誠｜療癒讀本

> 先把文言讀懂，再把日子過慢。  
> 整理：鄭煒達

| 首頁 | 章節頁 |
| --- | --- |
| ![首頁預覽](docs/preview-home.jpg) | ![章節預覽](docs/preview-chapter.jpg) |

### 卷一十章目錄

![卷一十章目錄](docs/preview-chapters.jpg)

### 卷二目錄

![卷二目錄](docs/preview-jingcheng-chapters.jpg)

一個以《通玄真經》卷一〈道原〉十章、卷二〈精誠〉連載中為材料的靜態閱讀網站。每一章都有：

**原文 → 白話 → 字詞小注 → 深讀 → 生活運用 → 修身 → 養心 → 健康 → 圖片提示詞 → 金句**

風格設定：療癒、自然、健康色彩（米紙白、苔綠、霧藍、暖金、陶土）。

- 網站首頁：`index.html`
- 第一章 有物混成：`chapters/01-youwu-huncheng.html`
- 第二章 大丈夫：`chapters/02-dazhangfu.html`
- 第三章 虛平清靜：`chapters/03-xuping-qingjing.html`
- 第四章 真人：`chapters/04-zhenren.html`
- 第五章 孔子問道：`chapters/05-kongzi-wendao.html`
- 第六章 人生而靜：`chapters/06-rensheng-erjing.html`
- 第七章 遺物反己：`chapters/07-yiwu-fanji.html`
- 第八章 水為道：`chapters/08-shui-weidao.html`
- 第九章 柔弱以靜：`chapters/09-rouruo-yijing.html`
- 第十章 機械之心：`chapters/10-jixie-zhixin.html`
- 卷二 精誠：`jingcheng/index.html`
- 卷二第一章 天致其高：`jingcheng/01-tianzhi-qigao.html`
- 卷二第二章 神明：`jingcheng/02-shenming.html`
- 卷二第三章 全性保真：`jingcheng/03-quanxing-baozhen.html`
- 卷二第四章 若鏡：`jingcheng/04-ruojing.html`
- 卷二第五章 黃帝之治：`jingcheng/05-huangdi-zhizhi.html`
- 卷二第六章 道散為德：`jingcheng/06-daosan-weide.html`
- 卷二第七章 神越言華：`jingcheng/07-shenyue-yanhua.html`
- 卷二第八章 聖人之游：`jingcheng/08-shengren-zhiyou.html`
- 圖片提示詞總表：`image-prompts.md`
- GitHub：<https://github.com/wei208cheng-ui/Weiterdi-tongxuan-zhenjing>
- 線上閱讀：<https://wei208cheng-ui.github.io/Weiterdi-tongxuan-zhenjing/>

## 收錄範圍

前三章依所提供〈道原〉開篇三段整理；第四至第十章依維基文庫《文子・卷一》整理，並參四部叢刊本。卷一〈道原〉十章，至此完結；卷二〈精誠〉依維基文庫《文子・卷二》整理，目前連載第一至第八章。網站主視覺為本地原創 SVG，章節中的圖片提示詞則供讀者用於圖像生成工具。

## 本機預覽

```bash
cd tongxuan-zhenjing
python3 -m http.server 8000
# 開 http://localhost:8000
```

也可以直接雙擊 `index.html`。所有資源都是相對路徑，沒有外部字體或 CDN 依賴。

## 部署到 GitHub Pages

### 方法一：使用內附的 Actions 工作流程

1. 使用已建立的 repository：`wei208cheng-ui/Weiterdi-tongxuan-zhenjing`。
2. 將本資料夾的內容推送到 `main` 分支。
3. 進入 **Settings → Pages → Build and deployment**，把 Source 設為 **GitHub Actions**。
4. 推送後，`.github/workflows/pages.yml` 會自動部署。網址為：
   `https://wei208cheng-ui.github.io/Weiterdi-tongxuan-zhenjing/`

```bash
git init -b main
git add .
git commit -m "Add 通玄真經・道原 healing reading site"
git remote add origin https://github.com/wei208cheng-ui/Weiterdi-tongxuan-zhenjing.git
git push -u origin main
```

### 方法二：由分支直接部署

1. 將內容推送到 repository 的 `main` 分支。
2. **Settings → Pages → Build and deployment** 選 **Deploy from a branch**。
3. Branch 選 `main`，資料夾選 `/ (root)`。

站內所有路徑都是相對路徑，放在 project site 或自訂網域都可以。

## 檔案結構

```text
tongxuan-zhenjing/
├── index.html
├── chapters/
│   ├── 01-youwu-huncheng.html
│   ├── 02-dazhangfu.html
│   ├── 03-xuping-qingjing.html
│   ├── 04-zhenren.html
│   ├── 05-kongzi-wendao.html
│   ├── 06-rensheng-erjing.html
│   ├── 07-yiwu-fanji.html
│   ├── 08-shui-weidao.html
│   ├── 09-rouruo-yijing.html
│   └── 10-jixie-zhixin.html
├── jingcheng/
│   ├── index.html
│   ├── 01-tianzhi-qigao.html
│   ├── 02-shenming.html
│   ├── 03-quanxing-baozhen.html
│   ├── 04-ruojing.html
│   ├── 05-huangdi-zhizhi.html
│   ├── 06-daosan-weide.html
│   ├── 07-shenyue-yanhua.html
│   └── 08-shengren-zhiyou.html
├── assets/
│   ├── style.css
│   ├── app.js
│   ├── art-01.svg
│   ├── art-02.svg
│   ├── art-03.svg
│   ├── art-04.svg
│   ├── art-05.svg
│   ├── art-06.svg
│   ├── art-07.svg
│   ├── art-08.svg
│   ├── art-09.svg
│   ├── art-10.svg
│   ├── art-11.svg
│   └── favicon.svg
├── docs/                   # 首頁、章節、卷一與卷二目錄預覽圖
├── src/                    # 頁面內容原稿（由 build.py 嵌入共用頁首頁尾）
├── tools/build.py          # 產生根目錄靜態頁
├── image-prompts.md        # 三十六組圖片提示詞總表
├── README.md
└── .github/workflows/pages.yml
```

重建頁面（改動 `src/` 後）：

```bash
python3 tools/build.py
```

## 功能

- 閱讀進度條
- 章節目錄自動高亮
- 圖片提示詞一鍵複製
- 響應式手機版
- 尊重 `prefers-reduced-motion`
- 列印樣式
- 語意標籤、鍵盤焦點與跳至內容連結

沒有使用追蹤、外部字體或前端框架。

## 文本與版本說明

- 底本：前三章依讀者提供的〈道原〉開篇三段；第四至第十章依維基文庫《文子・卷一》，並參《通玄真經》四部叢刊本。卷二第一至第四章依維基文庫《文子・卷二》，並參四部叢刊本。標點與異體字略作整理。
- 通行本可參：<https://zh.wikisource.org/wiki/文子/卷一>、<https://zh.wikisource.org/wiki/通玄真經>
- 已標注的異文包括：「表之不盈一握」通行本多作「卷之不盈一握」；「照見天下」通行本或作「照明天下」；「反者道之常」的「反」通「返」，亦有循環反覆之義。
- 新增章節的異文：「形究而神杜」從四部叢刊本及朱弁注，維基文庫作「神壯」；「內不夫情」從他本作「內不失情」；「性之害也」或作「性之欲也」；「即乎無垠」或作「即乎無門」；「神德不全於身者，不知何遠之能懷」從朱弁注本，維基文庫作「能壞」。
- 第七章「虛無恬愉者，萬物之祖也」依通行本補足維基文庫脫文；第十章「古者民童蒙」一段，維基文庫重出於前章，今依十段本收於卷末。
- 卷二第一章「仰上之德，象主之旨」「精誠弗至」從通行本，維基文庫作「仰上之象，主之旨」「精誠弗包」；第二章「國之殂亡」或作「沮亡」；第四章「若圍之與革」一本作「若韋之與革」。
- 卷二第五章「調日月之行」或作「理日月之行」；「自養」從通行本，維基文庫作「罔養」；「要繆」或作「要妙」。第六章「無事之際」或作「無事之業」。第八章「大無」或作「太無」；「矯世俗」或作「矯世」；「命自有外」或作「命有在外」。
- 卷二第二章景星、黃龍、鳳凰、醴泉、日月薄蝕、冬雷夏霜等，屬古代祥瑞與災異語彙，本站作象徵性閱讀，不主張字面的超自然因果。
- 第四章「有道則隱，無道則見」與《論語》常見的「有道則見，無道則隱」相反，非誤植。
- 〈道原〉中「虹霓不見」「獸胎不殰」等，屬於古代天人相應與祥異敘事；本網站作象徵性閱讀，不主張字面上的超自然因果。

## 授權與免責

- 《通玄真經》原文屬公版。
- 白話、深讀、生活運用、修身、養心、健康、圖片提示詞與網站設計，由 **鄭煒達** 整理撰寫；轉載請註明整理者。
- 本站是經典閱讀與生活反思，**不構成醫療建議**。若有持續的身心不適，請尋求合格醫師或心理專業協助。

---

願這些章，像一杯杯溫水，不急，卻能慢慢解渴。
