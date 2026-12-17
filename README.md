<p align="center">
  <img alt="TTML 修改" src="assets/banner.svg" width="860">
</p>

<p align="center">
<a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="当前版本 v2.0.6" src="assets/buttons/version.svg" width="88" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai/commits/main"><img alt="Last Commit" src="assets/buttons/last-commit.svg" width="111" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai"><img alt="Repo Size" src="assets/buttons/repo-size.svg" width="100" height="32"></a>
</p>

# TTML 修改

<p align="center">在浏览器里处理 TTML 同步歌词：补注音、做翻译、简繁互转，改完导出或嵌回 MP3 / FLAC。<br>文件不上传，打开就能用。界面可一键切繁體。</p>

<p align="center"><img alt="在线使用" src="assets/heads/online.svg" width="150" height="44"></p>

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="TTML 修改" src="assets/buttons/ttml.svg" width="109" height="32"></a>
  <a href="https://developed-fuchsia-a8puvuns.edgeone.dev/"><img alt="EdgeOne 在线使用" src="assets/buttons/edgeone.svg" width="103" height="32"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="assets/buttons/release.svg" width="115" height="32"></a>
</p>

不用安装、不用注册。GitHub Pages 是最新版（当前 v2.0.6）；EdgeOne 入口暂时还是旧版，同步好之前建议用 Pages。想离线用，下 Release 里的单文件版，下载后双击打开就行。

第一次用先看[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)，文件隐私、API Key、版权说明都在里面，写得很直白。

<p align="center"><img alt="功能一览" src="assets/heads/features.svg" width="150" height="44"></p>

<p align="center">
  <img alt="注音逐词对齐" src="assets/cards/roman.svg" width="380">
  <img alt="翻译整行理解" src="assets/cards/trans.svg" width="380">
</p>
<p align="center">
  <img alt="歌曲文件置顶" src="assets/cards/load.svg" width="380">
  <img alt="歌词板预览" src="assets/cards/board.svg" width="380">
</p>
<p align="center">
  <img alt="简繁互转" src="assets/cards/s2t.svg" width="380">
  <img alt="导出与直嵌" src="assets/cards/embed.svg" width="380">
</p>

- 注音和翻译各一个按钮，点哪个生成哪个，按钮下面有各自的进度条
- 新的生成成功才盖掉旧的，盖错了能撤销；哪行失败就标哪行，旧的保留，可以只重试失败行
- 开关只管显示和导出，关了数据还在，不会删
- 歌名、艺人、作词作曲这些开头信息不注音；中文署名不翻译，外语署名可以译
- 导出前有「变化内容」概览，这次改了什么一眼看清

<p align="center"><img alt="怎么用" src="assets/heads/steps.svg" width="130" height="44"></p>

<p align="center">
  <img alt="工作流程" src="assets/workflow.svg" width="760">
</p>

1. **载入**：先加歌曲文件（可选），有内嵌 TTML 会自动识别并载入；也可以直接拖 TTML / LRC 进来，或粘贴歌词代码
2. **处理**：在「歌曲文件辅助对时间轴」里点覆盖注音、覆盖翻译，边听边对轴也在这里
3. **预览**：歌词板实时看效果，逐行能改、能单行重译重注音
4. **导出**：下载处理后的 TTML，或直接嵌回 MP3 / FLAC

<p align="center"><img alt="注音语言" src="assets/heads/langs.svg" width="150" height="44"></p>

自动识别按行判断，识别出哪种语言就用哪种读音生成，严格对应、不串语言：日语出日语罗马音，绝不拿拼音凑；粤语出粤拼，声调数字默认不带。也可以手动选定一种，全曲都按这个走，跟歌词文字冲突的行会明确标失败，不会偷偷换成别的语言。

- **中国方言**：粤语、闽南语 / 台语、客家话、吴语、四川话、湘语、赣语、晋语、东北话、普通话
- **其他语言**：日语、韩语、俄语、乌克兰语、希腊语、阿拉伯语、希伯来语、泰语、印地语等

注音按词拆分、逐段对齐原文的时间分段，播放器里每个词上方都有注音，不会黏成一串。

<p align="center"><img alt="翻译和大模型" src="assets/heads/llm.svg" width="190" height="44"></p>

翻译是整行理解后再译，不搞中文加原文的拼贴。像 `Trou a a a ble` 这种拉长唱法会先还原成 Trouble 再译，译文尽量像歌词。背景歌词也会翻，不带整行外层括号。

默认走免费翻译；填了大模型 Key 就走大模型，支持 DeepSeek、小米 MiMo、Kimi、腾讯混元、通义千问、智谱 GLM、OpenAI、Gemini，也能接任意 OpenAI 兼容接口，各家都是现行模型。Key 填好会自动加密存在本机浏览器里，刷新自动恢复，不用每次重填；换站点或换浏览器要重新填，导出文件里不会带 Key。

<p align="center"><img alt="简繁转换" src="assets/heads/s2t.svg" width="150" height="44"></p>

歌词里的中文可以一键简→繁、繁→简，只转中文，外文原文和时间轴都不动，转错了能撤销。界面本身也能切换：顶部「繁體」按钮点一下全站变繁體，再点切回简体，选择会记住；歌词内容不跟着界面变。

<p align="center"><img alt="隐私" src="assets/heads/privacy.svg" width="110" height="44"></p>

歌词和歌曲文件只在本机浏览器里处理，不上传。填了大模型 Key 时，歌词会发到你自己选的那家服务商生成翻译或注音，费用和规则按那家来。细则看[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)。

支持的格式：歌词 TTML（Apple Music 格式，含 transliterations / translations）；歌曲 MP3、FLAC、M4A、OGG、WAV（直嵌只支持 MP3 / FLAC）。

<p align="center"><img alt="联系" src="assets/heads/contact.svg" width="110" height="44"></p>

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email.svg" width="76" height="32"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo.svg" width="76" height="32"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease.svg" width="87" height="32"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin.svg" width="76" height="32"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x.svg" width="61" height="32"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram.svg" width="108" height="32"></a>
</p>

<p align="center">运营者 Rock · 用出问题或有想法，Telegram 找我最快。</p>
