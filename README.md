<div align="center">

# 🎨 Awesome Diffusion Acceleration Cache 🚀

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Papers: 148](https://img.shields.io/static/v1?label=Papers&message=148&color=ff69b4)
![Verified: 2026-07-23](https://img.shields.io/static/v1?label=Verified&message=2026-07-23&color=success)
![Metadata: arXiv synced](https://img.shields.io/static/v1?label=Metadata&message=arXiv+synced&color=informational)

**A verified and taxonomy-driven collection of cache, reuse, and forecasting methods for efficient generative diffusion and flow-matching inference.**

*Titles, author order, submission dates, revision dates, categories, DOI, and journal references are synchronized from arXiv.*

</div>

## 🧭 Quick Navigation

- [✨ At a Glance](#-at-a-glance)
- [🔎 Curation and Date Policy](#-curation-and-date-policy)
- [🧩 Taxonomy](#-taxonomy)
- [📝 Papers](#-papers)
  - [2026](#-2026)
  - [2025](#-2025)
  - [2024](#-2024)
  - [2023](#-2023)
- [🤝 Contributing](#-contributing)

## ✨ At a Glance

<div align="center">

![Total papers: 148](https://img.shields.io/static/v1?label=Total+papers&message=148&color=ff69b4)
![2025–2026: 122](https://img.shields.io/static/v1?label=2025%E2%80%932026&message=122&color=blueviolet)
![Revised papers: 74](https://img.shields.io/static/v1?label=Revised+papers&message=74&color=informational)
![Core methods: 100](https://img.shields.io/static/v1?label=Core+methods&message=100&color=brightgreen)
![Systems: 6](https://img.shields.io/static/v1?label=Systems&message=6&color=orange)
![Adjacent: 39](https://img.shields.io/static/v1?label=Adjacent&message=39&color=yellow)

![Image: 70](https://img.shields.io/static/v1?label=Image&message=70&color=2ea44f)
![Video: 38](https://img.shields.io/static/v1?label=Video&message=38&color=1f6feb)
![3D / 4D: 5](https://img.shields.io/static/v1?label=3D+%2F+4D&message=5&color=0ea5e9)
![World models: 9](https://img.shields.io/static/v1?label=World+models&message=9&color=d73a49)
![WAM: 2](https://img.shields.io/static/v1?label=WAM&message=2&color=fb7185)
![Diffusion LLM: 19](https://img.shields.io/static/v1?label=Diffusion+LLM&message=19&color=8a2be2)
![Policy: 6](https://img.shields.io/static/v1?label=Policy&message=6&color=f9c513)

</div>

## 🔎 Curation and Date Policy

- **Core scope:** skip, reuse, forecast, compress, or share intermediate computation during iterative diffusion or flow-matching inference.
- **Adjacent scope:** image/video/3D generation, world models, World Action Models (WAMs), diffusion policies, scientific diffusion, and diffusion language models are labeled explicitly.
- **Authoritative metadata:** title, complete author order, first submission, latest revision, primary category, DOI, and journal reference come from the arXiv API.
- **Date convention:** papers are grouped by their first arXiv submission date—not the arXiv identifier prefix, announcement month, or an unverified venue date.
- **Anti-hallucination rule:** entries without a public primary source are excluded; uncertain taxonomy values remain `unspecified` instead of being guessed.
- **Canonical data:** full author lists and metadata live in [`Paperlists.csv`](Paperlists.csv). Run `python scripts/sync_arxiv_metadata.py` before regenerating this page.

## 🧩 Taxonomy

The labels deliberately separate **what is cached**, **how it is reused**, and **when it is refreshed**.

| Visual label | Axis | Examples |
|---|---|---|
| ![Method: TeaCache](https://img.shields.io/static/v1?label=Method&message=TeaCache&color=blue) | Method name | TeaCache, ToCa, TaylorSeer |
| ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) | Task or modality | image, video, 3D, world model, WAM, policy, audio, diffusion LLM |
| ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) | Cached object | feature, block/layer, token, attention/KV, latent |
| ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) | Reuse mechanism | direct reuse, delta reuse, forecasting, correction |
| ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) | Refresh policy | fixed, similarity-aware, error-aware, search-based |
| ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success) | Extra optimization | training-free, learned, system |

## 📝 Papers

### 🗓 2026

<details open>
<summary><b>2026 · 58 papers</b></summary>

- **[148] CachedSearch: Training-Free Cached Exploration for Test-Time Search in Video Diffusion**

  *Shreshth Saini; Neil Birkbeck; Yilin Wang; Balu Adsumilli; Alan C. Bovik*

  [Paper](https://arxiv.org/abs/2607.23159) · [Code](https://github.com/shreshthsaini/CachedSearch) · `submitted 2026-07-25` · `revised 2026-07-30` · `cs.AI`

  ![Method: CachedSearch](https://img.shields.io/static/v1?label=Method&message=CachedSearch&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[147] Evolving Cache Schedules for Fast Diffusion Policy Inference**

  *Siying Wang; Kangye Ji; Di Wang; Fei Cheng*

  [Paper](https://arxiv.org/abs/2607.20293) · [Code](https://github.com/pillom/EVO) · `submitted 2026-07-22` · `revised same as submission` · `cs.CV`

  ![Method: EVO](https://img.shields.io/static/v1?label=Method&message=EVO&color=blue) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: budget/search](https://img.shields.io/static/v1?label=Policy&message=budget%2Fsearch&color=d4a017)

- **[146] DiTango: Cost-Effective Parallel Diffusion Generation with Selective Attention State Reuse**

  *Yuyang Chen; Runxin Zhong; Zan Zong; Hengjie Li; Yuyang Jin; Jidong Zhai*

  [Paper](https://arxiv.org/abs/2607.15650) · [DOI](https://doi.org/10.1145/3806645.3807581) · `submitted 2026-07-17` · `revised same as submission` · `cs.CV`

  ![Method: DiTango](https://img.shields.io/static/v1?label=Method&message=DiTango&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017)

  <sub>Published reference: The 35th International Symposium on High-Performance Parallel and Distributed Computing (HPDC'26), July 13--16, 2026, Cleveland, OH, USA</sub>

- **[145] LaCache: Exact Caching and Precision-Adaptive Inference for Diffusion Large Language Models**

  *Xingru Chen; Zelang Liang; Yongjia Ma; Jiqing Zhan; Shuling Yang; Lian Wen et al.*

  [Paper](https://arxiv.org/abs/2607.16339) · `submitted 2026-07-16` · `revised 2026-07-22` · `cs.AI`

  ![Method: LaCache](https://img.shields.io/static/v1?label=Method&message=LaCache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[144] CODA: Algorithm-Hardware Co-design for Edge Video Diffusion via NMP-Enabled Compute-Cache Operator Disaggregation**

  *Yuanpeng Zhang; YuXuan Wu; Yitong Xiao; Chenhao Xue; Yi Ren; Cong Li et al.*

  [Paper](https://arxiv.org/abs/2607.14908) · `submitted 2026-07-16` · `revised same as submission` · `cs.AR`

  ![Method: CODA](https://img.shields.io/static/v1?label=Method&message=CODA&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[143] ACID: Adaptive Caching for vIDeo generation**

  *Om Agrawal; Saurabh Agarwal; Aditya Akella*

  [Paper](https://arxiv.org/abs/2607.12358) · `submitted 2026-07-14` · `revised 2026-07-16` · `cs.CV`

  ![Method: ACID](https://img.shields.io/static/v1?label=Method&message=ACID&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[142] Training-Free Acceleration for Vision-Language-Action Models with Action Caching and Refinement**

  *Ryuji Oi; Hikari Otsuka; Kosuke Matsushima; Yuki Ichikawa; Masato Motomura; Tatsuya Kaneko et al.*

  [Paper](https://arxiv.org/abs/2607.06370) · `submitted 2026-07-07` · `revised same as submission` · `cs.RO`

  ![Method: ActionCache](https://img.shields.io/static/v1?label=Method&message=ActionCache&color=blue) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[141] Omni-Flow: A Unified Workflow Orchestration and Distributed KV Cache Sharing Framework for Multimodal Inference**

  *Bin Xiao; Jingfu Dong; Changran Wang; Yitian Chen; Xiaoyu Zhao; Yuqi Peng et al.*

  [Paper](https://arxiv.org/abs/2606.31093) · `submitted 2026-06-30` · `revised same as submission` · `cs.DC`

  ![Method: Omni-Flow](https://img.shields.io/static/v1?label=Method&message=Omni-Flow&color=blue) ![Scope: multimodal](https://img.shields.io/static/v1?label=Scope&message=multimodal&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[140] OTCache: Optimal Transport for Geometry-Aware Caching in Diffusion Models**

  *Huanlin Gao; Fang Zhao; Qiang Hui; Fuyuan Shi; Shaoan Zhao; Yantao Li et al.*

  [Paper](https://arxiv.org/abs/2606.31026) · [Code](https://github.com/UnicomAI/OTCache) · `submitted 2026-06-30` · `revised same as submission` · `cs.LG`

  ![Method: OTCache](https://img.shields.io/static/v1?label=Method&message=OTCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017)

- **[139] NaviCache: Test-Time Self-Calibration Caching for Video Generation**

  *Zheqi Lv; Zhibo Zhu; Jinke Wang; Qi Tian; Shengyu Zhang; Zhengyu Chen et al.*

  [Paper](https://arxiv.org/abs/2606.26795) · `submitted 2026-06-25` · `revised 2026-07-11` · `cs.CV`

  ![Method: NaviCache](https://img.shields.io/static/v1?label=Method&message=NaviCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[138] LearniBridge: Learnable Calibration of Feature Caching for Diffusion Models Acceleration**

  *Xuyue Huang; Zhe Chen; Wang Shen; Xiao-Ping Zhang*

  [Paper](https://arxiv.org/abs/2606.26778) · [Code](https://github.com/Iiiiiiirene/LearniBridge) · `submitted 2026-06-25` · `revised same as submission` · `cs.CV`

  ![Method: LearniBridge](https://img.shields.io/static/v1?label=Method&message=LearniBridge&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[137] Chorus II: Cross-Request Sparsity Reuse for Efficient Image-to-Video Generation**

  *Hao Liu; Chenghuan Huang; Hao Liu; Xing Cai; Chen Li; Ziyang Ma et al.*

  [Paper](https://arxiv.org/abs/2606.25040) · `submitted 2026-06-23` · `revised same as submission` · `cs.CV`

  ![Method: Chorus II](https://img.shields.io/static/v1?label=Method&message=Chorus+II&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: request](https://img.shields.io/static/v1?label=Unit&message=request&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017)

- **[136] Kamera: Unified Position-Invariant Multimodal KV Cache for Training-Free Reuse**

  *Bole Ma; Jan Eitzinger; Harald Koestler; Gerhard Wellein*

  [Paper](https://arxiv.org/abs/2606.23581) · `submitted 2026-06-22` · `revised same as submission` · `cs.DC`

  ![Method: Kamera](https://img.shields.io/static/v1?label=Method&message=Kamera&color=blue) ![Scope: multimodal](https://img.shields.io/static/v1?label=Scope&message=multimodal&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[135] HERALD: High-Throughput Block Diffusion LLM Serving via CPU-GPU Cooperative KV Cache Retrieval**

  *Omin Kwon; Doyeon Kim; Jongseok Park; Seung Yul Lee; Ion Stoica; Jae W. Lee*

  [Paper](https://arxiv.org/abs/2606.21633) · `submitted 2026-06-19` · `revised same as submission` · `cs.LG`

  ![Method: HERALD](https://img.shields.io/static/v1?label=Method&message=HERALD&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[134] MoECa: Aligning Feature Reuse with Expert Decomposition in Diffusion Transformers**

  *Maoliang Li; Haojing Chen; Jiayu Chen; Zihao Zheng; Xinhao Sun; Hailong Zou et al.*

  [Paper](https://arxiv.org/abs/2606.15615) · `submitted 2026-06-14` · `revised same as submission` · `cs.LG`

  ![Method: MoECa](https://img.shields.io/static/v1?label=Method&message=MoECa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[133] Budget-Constrained Step-Level Diffusion Caching**

  *Mingkun Lei; Tong Zhao; Liangyu Yuan; Chi Zhang*

  [Paper](https://arxiv.org/abs/2606.13496) · [Code](https://github.com/Westlake-AGI-Lab/BudCache) · `submitted 2026-06-11` · `revised same as submission` · `cs.CV`

  ![Method: BCS](https://img.shields.io/static/v1?label=Method&message=BCS&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: budget/search](https://img.shields.io/static/v1?label=Policy&message=budget%2Fsearch&color=d4a017)

- **[132] C$^3$ache: Accelerating World Action Models with Cross Inference Chunk Cache**

  *Weisen Zhao; Lam Nguyen; Zhicong Lu; Yuzhang Shang*

  [Paper](https://arxiv.org/abs/2606.08962) · `submitted 2026-06-08` · `revised same as submission` · `cs.LG`

  ![Method: C3ache](https://img.shields.io/static/v1?label=Method&message=C3ache&color=blue) ![Scope: WAM](https://img.shields.io/static/v1?label=Scope&message=WAM&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Unit: request](https://img.shields.io/static/v1?label=Unit&message=request&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: cross-chunk](https://img.shields.io/static/v1?label=Policy&message=cross-chunk&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[131] AHA-WAM:Asynchronous Horizon-Adaptive World-Action Modeling with Observation-Guided Context Routing**

  *Jisong Cai; Long Ling; Shiwei Chu; Zhongshan Liu; Jiayue Kang; Zhixuan Liang et al.*

  [Paper](https://arxiv.org/abs/2606.09811) · `submitted 2026-06-08` · `revised same as submission` · `cs.RO`

  ![Method: AHA-WAM](https://img.shields.io/static/v1?label=Method&message=AHA-WAM&color=blue) ![Scope: WAM](https://img.shields.io/static/v1?label=Scope&message=WAM&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: hierarchical](https://img.shields.io/static/v1?label=Policy&message=hierarchical&color=d4a017) ![Policy: rolling-memory](https://img.shields.io/static/v1?label=Policy&message=rolling-memory&color=d4a017) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[130] Less Is More: Training-Free Acceleration Framework of 3D Diffusion Models for Low-Count PET Denoising via Global-Local Trajectory Reduction**

  *Yuhan Liu; Scott M. Leonard; Marlee Crews; Muhannad Fadhel; Jinkui Hao; Tianqi Chen et al.*

  [Paper](https://arxiv.org/abs/2606.08751) · `submitted 2026-06-07` · `revised same as submission` · `cs.CV`

  ![Method: GLTR](https://img.shields.io/static/v1?label=Method&message=GLTR&color=blue) ![Scope: 3D](https://img.shields.io/static/v1?label=Scope&message=3D&color=brightgreen) ![Scope: medical](https://img.shields.io/static/v1?label=Scope&message=medical&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: fixed/heuristic](https://img.shields.io/static/v1?label=Policy&message=fixed%2Fheuristic&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[129] ReCache: Learning Budget-Aware Caching Schedules for Diffusion Models via REINFORCE**

  *Mishan Aliev; Eva Neudachina; Ilya Bykov; Aleksandr Oganov; Kirill Struminsky; Aibek Alanov et al.*

  [Paper](https://arxiv.org/abs/2606.06060) · [Code](https://github.com/thecrazymage/ReCache) · `submitted 2026-06-04` · `revised same as submission` · `cs.CV`

  ![Method: ReCache](https://img.shields.io/static/v1?label=Method&message=ReCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: budget/search](https://img.shields.io/static/v1?label=Policy&message=budget%2Fsearch&color=d4a017) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[128] WaveFilter: Enhancing the Long-Context Capability of Diffusion LLMs via Wavelet-Guided KV Cache Filtering**

  *Jinnan Yang; Yan Wang; Zhen Bi; Kehao Wu; Xiaojie Li; Jungang Lou et al.*

  [Paper](https://arxiv.org/abs/2606.00724) · `submitted 2026-05-30` · `revised same as submission` · `cs.CL`

  ![Method: WaveFilter](https://img.shields.io/static/v1?label=Method&message=WaveFilter&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[127] Light Interaction: Training-Free Inference Acceleration for Interactive Video World Models**

  *Jiacheng Lu; Haoyi Zhu; Sipei Yi; Enze Xie; Yu Li; Cheng Zhuo*

  [Paper](https://arxiv.org/abs/2605.31158) · `submitted 2026-05-29` · `revised 2026-06-18` · `cs.CV`

  ![Method: Light Interaction](https://img.shields.io/static/v1?label=Method&message=Light+Interaction&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Unit: model output](https://img.shields.io/static/v1?label=Unit&message=model+output&color=orange) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[126] VideoMLA: Low-Rank Latent KV Cache for Minute-Scale Autoregressive Video Diffusion**

  *Hidir Yesiltepe; Jiazhen Hu; Tuna Han Salih Meral; Adil Kaan Akan; Kaan Oktay; Hoda Eldardiry et al.*

  [Paper](https://arxiv.org/abs/2605.30351) · `submitted 2026-05-28` · `revised same as submission` · `cs.CV`

  ![Method: VideoMLA](https://img.shields.io/static/v1?label=Method&message=VideoMLA&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Unit: latent](https://img.shields.io/static/v1?label=Unit&message=latent&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[125] Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM**

  *Tianyi Wu; Xiaoxi Sun; Yanhua Jiao; Yulin Li; Yixin Chen; YunHao Cao et al.*

  [Paper](https://arxiv.org/abs/2606.26120) · [Code](https://github.com/TianyiWu233/DYNAMIC-DLLM) · `submitted 2026-05-27` · `revised same as submission` · `cs.CL`

  ![Method: Dynamic-dLLM](https://img.shields.io/static/v1?label=Method&message=Dynamic-dLLM&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Policy: budget/search](https://img.shields.io/static/v1?label=Policy&message=budget%2Fsearch&color=d4a017) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[124] Enabling KV Caching of Shared Prefix for Diffusion Language Models**

  *Younghun Go; Jaehoon Han; Changyong Shin; Chuck Yoo; Gyeongsik Yang*

  [Paper](https://arxiv.org/abs/2606.07571) · `submitted 2026-05-26` · `revised 2026-07-02` · `cs.LG`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[123] Quantized Keys Steal Attention: Bias Correction for KV-Cache Compression in Video Diffusion**

  *Tuna Tuncer; Felix Becker; Thomas Pfeil*

  [Paper](https://arxiv.org/abs/2605.26266) · `submitted 2026-05-25` · `revised same as submission` · `cs.LG`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[122] DiSC: Resolution-Scalable Acceleration of Diffusion Models by Exploiting Sparsity and Cached Token Reuse with Hash-based Distribution**

  *Jieon Yoon; Hangyeol Lee; Jaehoon Heo; Joo-Young Kim*

  [Paper](https://arxiv.org/abs/2605.25798) · `submitted 2026-05-25` · `revised same as submission` · `cs.AR`

  ![Method: DiSC](https://img.shields.io/static/v1?label=Method&message=DiSC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[121] Trajectory-Consistent Calibration for Cache-Accelerated Diffusion Models**

  *Mingyu Liang; Dingkun Xu; Jingwei Xu*

  [Paper](https://arxiv.org/abs/2605.24870) · `submitted 2026-05-24` · `revised same as submission` · `cs.CV`

  ![Method: TCC](https://img.shields.io/static/v1?label=Method&message=TCC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[120] Accelerating Rectified Flow Models via Trajectory-Aware Caching**

  *Xiao Liu; Kai Liu; Naiyang Guan; Hongliang Lu; Zhixin Wang; Zhikai Chen et al.*

  [Paper](https://arxiv.org/abs/2605.16789) · `submitted 2026-05-16` · `revised same as submission` · `cs.CV`

  ![Method: TACache](https://img.shields.io/static/v1?label=Method&message=TACache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[119] On the Limits of Latent Reuse in Diffusion Models**

  *Yifeng Yu; Lu Yu*

  [Paper](https://arxiv.org/abs/2605.13448) · `submitted 2026-05-13` · `revised same as submission` · `stat.ML`

  ![Method: Latent Reuse Limits](https://img.shields.io/static/v1?label=Method&message=Latent+Reuse+Limits&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: latent](https://img.shields.io/static/v1?label=Unit&message=latent&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[118] Forcing-KV: Hybrid KV Cache Compression for Efficient Autoregressive Video Diffusion Models**

  *Yicheng Ji; Zhizhou Zhong; Jun Zhang; Qin Yang; XiTai Jin; Ying Qin et al.*

  [Paper](https://arxiv.org/abs/2605.09681) · `submitted 2026-05-10` · `revised same as submission` · `cs.CV`

  ![Method: Forcing-KV](https://img.shields.io/static/v1?label=Method&message=Forcing-KV&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[117] FlashClear: Ultra-Fast Image Content Removal via Efficient Step Distillation and Feature Caching**

  *Yixin Tang; Jiawei Guo; Junxian Li; Zhiteng Li; Jixin Zhao; Bingya Zhang et al.*

  [Paper](https://arxiv.org/abs/2605.09003) · `submitted 2026-05-09` · `revised 2026-05-12` · `cs.CV`

  ![Method: FlashClear](https://img.shields.io/static/v1?label=Method&message=FlashClear&color=blue) ![Scope: editing](https://img.shields.io/static/v1?label=Scope&message=editing&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[116] Polestar: Drift-Aware Cache Calibration and Token Commitment for Efficient Inference of Diffusion LLMs**

  *Mingyu Lee; Akshat Ramachandran; Souvik Kundu; Tushar Krishna*

  [Paper](https://arxiv.org/abs/2607.14107) · `submitted 2026-05-07` · `revised same as submission` · `cs.CL`

  ![Method: Polestar](https://img.shields.io/static/v1?label=Method&message=Polestar&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

- **[115] DARE: Diffusion Language Model Activation Reuse for Efficient Inference**

  *Natalia Frumkin; Bokun Wang; Hung-Yueh Chiang; Chi-Chih Chang; Mohamed S. Abdelfattah; Diana Marculescu*

  [Paper](https://arxiv.org/abs/2605.08134) · [Code](https://github.com/enyac-group/DARE) · `submitted 2026-05-01` · `revised same as submission` · `cs.LG`

  ![Method: DARE](https://img.shields.io/static/v1?label=Method&message=DARE&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[114] Accelerating Frequency Domain Diffusion Models with Error-Feedback Event-Driven Caching**

  *Dong Liu; Haisheng Wang; Yanxuan Yu*

  [Paper](https://arxiv.org/abs/2604.22901) · [Code](https://github.com/NoakLiu/FastFourierDiffusion) · `submitted 2026-04-24` · `revised same as submission` · `cs.LG`

  ![Method: EFCache](https://img.shields.io/static/v1?label=Method&message=EFCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[113] X-Cache: Cross-Chunk Block Caching for Few-Step Autoregressive World Models Inference**

  *Yixiao Zeng; Jianlei Zheng; Chaoda Zheng; Shijia Chen; Mingdian Liu; Tongping Liu et al.*

  [Paper](https://arxiv.org/abs/2604.20289) · `submitted 2026-04-22` · `revised 2026-05-05` · `cs.CV`

  ![Method: X-Cache](https://img.shields.io/static/v1?label=Method&message=X-Cache&color=blue) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[112] Beyond Few-Step Inference: Accelerating Video Diffusion Transformer Model Serving with Inter-Request Caching Reuse**

  *Hao Liu; Ye Huang; Chenghuan Huang; Zhenyi Zheng; Jiangsu Du; Ziyang Ma et al.*

  [Paper](https://arxiv.org/abs/2604.04451) · `submitted 2026-04-06` · `revised same as submission` · `cs.CV`

  ![Method: Inter-Request Cache](https://img.shields.io/static/v1?label=Method&message=Inter-Request+Cache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: request](https://img.shields.io/static/v1?label=Unit&message=request&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[111] Accelerating Diffusion-based Video Editing via Heterogeneous Caching: Beyond Full Computing at Sampled Denoising Timestep**

  *Tianyi Liu; Ye Lu; Linfeng Zhang; Chen Cai; Jianjun Gao; Yi Wang et al.*

  [Paper](https://arxiv.org/abs/2603.24260) · `submitted 2026-03-25` · `revised same as submission` · `cs.CV`

  ![Method: HeteroCache](https://img.shields.io/static/v1?label=Method&message=HeteroCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: editing](https://img.shields.io/static/v1?label=Scope&message=editing&color=brightgreen) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[110] WorldCache: Content-Aware Caching for Accelerated Video World Models**

  *Umair Nawaz; Ahmed Heakl; Ufaq Khan; Abdelrahman Shaker; Salman Khan; Fahad Shahbaz Khan*

  [Paper](https://arxiv.org/abs/2603.22286) · `submitted 2026-03-23` · `revised same as submission` · `cs.CV`

  ![Method: WorldCache](https://img.shields.io/static/v1?label=Method&message=WorldCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[109] EntropyCache: Decoded Token Entropy Guided KV Caching for Diffusion Language Models**

  *Minsoo Cheong; Donghyun Son; Woosang Lim; Sungjoo Yoo*

  [Paper](https://arxiv.org/abs/2603.18489) · [Code](https://github.com/mscheong01/EntropyCache) · `submitted 2026-03-19` · `revised same as submission` · `cs.CL`

  ![Method: EntropyCache](https://img.shields.io/static/v1?label=Method&message=EntropyCache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

- **[108] WorldCache: Accelerating World Models for Free via Heterogeneous Token Caching**

  *Weilun Feng; Guoxin Fan; Haotong Qin; Mingqiang Wu; Yuqi Li; Xiangqi Li et al.*

  [Paper](https://arxiv.org/abs/2603.06331) · [Code](https://github.com/FofGofx/WorldCache) · `submitted 2026-03-06` · `revised 2026-06-01` · `cs.CV`

  ![Method: WorldCache](https://img.shields.io/static/v1?label=Method&message=WorldCache&color=blue) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[107] Frequency-Aware Error-Bounded Caching for Accelerating Diffusion Transformers**

  *Guandong Li*

  [Paper](https://arxiv.org/abs/2603.05315) · `submitted 2026-03-05` · `revised same as submission` · `cs.CV`

  ![Method: FEBCache](https://img.shields.io/static/v1?label=Method&message=FEBCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[106] SenCache: Accelerating Diffusion Model Inference via Sensitivity-Aware Caching**

  *Yasaman Haghighi; Alexandre Alahi*

  [Paper](https://arxiv.org/abs/2602.24208) · `submitted 2026-02-27` · `revised same as submission` · `cs.CV`

  ![Method: SenCache](https://img.shields.io/static/v1?label=Method&message=SenCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

- **[105] Relational Feature Caching for Accelerating Diffusion Transformers**

  *Byunggwan Son; Jeimin Jeon; Jeongwoo Choi; Bumsub Ham*

  [Paper](https://arxiv.org/abs/2602.19506) · `submitted 2026-02-23` · `revised same as submission` · `cs.CV`

  ![Method: RFC](https://img.shields.io/static/v1?label=Method&message=RFC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017)

- **[104] SeaCache: Spectral-Evolution-Aware Cache for Accelerating Diffusion Models**

  *Jiwoo Chung; Sangeek Hyun; MinKyu Lee; Byeongju Han; Geonho Cha; Dongyoon Wee et al.*

  [Paper](https://arxiv.org/abs/2602.18993) · `submitted 2026-02-22` · `revised 2026-03-24` · `cs.CV`

  ![Method: SeaCache](https://img.shields.io/static/v1?label=Method&message=SeaCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[103] CHAI: CacHe Attention Inference for text2video**

  *Joel Mathew Cherian; Ashutosh Muralidhara Bharadwaj; Vima Gupta; Anand Padmanabha Iyer*

  [Paper](https://arxiv.org/abs/2602.16132) · `submitted 2026-02-18` · `revised same as submission` · `cs.CV`

  ![Method: CHAI](https://img.shields.io/static/v1?label=Method&message=CHAI&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[102] AdaCorrection: Adaptive Offset Cache Correction for Accurate Diffusion Transformers**

  *Dong Liu; Yanxuan Yu; Ben Lengerich; Ying Nian Wu*

  [Paper](https://arxiv.org/abs/2602.13357) · `submitted 2026-02-13` · `revised 2026-05-08` · `cs.CV`

  ![Method: AdaCorrection](https://img.shields.io/static/v1?label=Method&message=AdaCorrection&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[101] Flow caching for autoregressive video generation**

  *Yuexiao Ma; Xuzhe Zheng; Jing Xu; Xiwei Xu; Feng Ling; Xiawu Zheng et al.*

  [Paper](https://arxiv.org/abs/2602.10825) · [Code](https://github.com/mikeallen39/FlowCache) · `submitted 2026-02-11` · `revised same as submission` · `cs.CV`

  ![Method: FlowCache](https://img.shields.io/static/v1?label=Method&message=FlowCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[100] FlashBlock: Attention Caching for Efficient Long-Context Block Diffusion**

  *Zhuokun Chen; Jianfei Cai; Bohan Zhuang*

  [Paper](https://arxiv.org/abs/2602.05305) · `submitted 2026-02-05` · `revised 2026-07-03` · `cs.CV`

  ![Method: FlashBlock](https://img.shields.io/static/v1?label=Method&message=FlashBlock&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[99] DisCa: Accelerating Video Diffusion Transformers with Distillation-Compatible Learnable Feature Caching**

  *Chang Zou; Changlin Li; Yang Li; Patrol Li; Jianbing Wu; Xiao He et al.*

  [Paper](https://arxiv.org/abs/2602.05449) · [Code](https://github.com/Tencent-Hunyuan/DisCa) · `submitted 2026-02-05` · `revised 2026-04-20` · `cs.CV`

  ![Method: DisCa](https://img.shields.io/static/v1?label=Method&message=DisCa&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: distillation-compatible](https://img.shields.io/static/v1?label=Training&message=distillation-compatible&color=6c757d)

- **[98] Quant VideoGen: Auto-Regressive Long Video Generation via 2-Bit KV-Cache Quantization**

  *Haocheng Xi; Shuo Yang; Yilong Zhao; Muyang Li; Han Cai; Xingyang Li et al.*

  [Paper](https://arxiv.org/abs/2602.02958) · [Code](https://github.com/svg-project/Quant-VideoGen) · `submitted 2026-02-03` · `revised 2026-05-05` · `cs.LG`

  ![Method: Quant VideoGen](https://img.shields.io/static/v1?label=Method&message=Quant+VideoGen&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[97] Fast Autoregressive Video Diffusion and World Models with Temporal Cache Compression and Sparse Attention**

  *Dvir Samuel; Issar Tzachor; Matan Levy; Michael Green; Gal Chechik; Rami Ben-Ari*

  [Paper](https://arxiv.org/abs/2602.01801) · `submitted 2026-02-02` · `revised 2026-06-12` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[96] SPA-Cache: Singular Proxies for Adaptive Caching in Diffusion Language Models**

  *Wenhao Sun; Rong-Cheng Tu; Yifu Ding; Zhao Jin; Jingyi Liao; Yongcheng Jing et al.*

  [Paper](https://arxiv.org/abs/2602.02544) · `submitted 2026-01-30` · `revised 2026-05-23` · `cs.LG`

  ![Method: SPA-Cache](https://img.shields.io/static/v1?label=Method&message=SPA-Cache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[95] Past- and Future-Informed KV Cache Policy with Salience Estimation in Autoregressive Video Diffusion**

  *Hanmo Chen; Chenghao Xu; Xu Yang; Xuan Chen; Cheng Deng*

  [Paper](https://arxiv.org/abs/2601.21896) · `submitted 2026-01-29` · `revised 2026-02-04` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

- **[94] Window-Diffusion: Accelerating Diffusion Language Model Inference with Windowed Token Pruning and Caching**

  *Fengrui Zuo; Zhiwei Ke; Yiming Liu; Wenqi Lou; Chao Wang; Xuehai Zhou*

  [Paper](https://arxiv.org/abs/2601.20332) · [Code](https://github.com/vhicrgit/Window-Diffusion) · `submitted 2026-01-28` · `revised 2026-02-01` · `cs.LG`

  ![Method: Window-Diffusion](https://img.shields.io/static/v1?label=Method&message=Window-Diffusion&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[93] Turbo4DGen: Ultra-Fast Acceleration for 4D Generation**

  *Yuanbin Man; Ying Huang; Zhile Ren; Miao Yin*

  [Paper](https://arxiv.org/abs/2603.29572) · `submitted 2026-01-24` · `revised same as submission` · `cs.GR`

  ![Method: Turbo4DGen](https://img.shields.io/static/v1?label=Method&message=Turbo4DGen&color=blue) ![Scope: 3D](https://img.shields.io/static/v1?label=Scope&message=3D&color=brightgreen) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[92] Forecast the Principal, Stabilize the Residual: Subspace-Aware Feature Caching for Efficient Diffusion Transformers**

  *Guantao Chen; Shikang Zheng; Yuqi Lin; Linfeng Zhang*

  [Paper](https://arxiv.org/abs/2601.07396) · `submitted 2026-01-12` · `revised same as submission` · `cs.CV`

  ![Method: SubspaceCache](https://img.shields.io/static/v1?label=Method&message=SubspaceCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[91] RadioDiff-Flux: Efficient Radio Map Construction via Generative Denoise Diffusion Model Trajectory Midpoint Reuse**

  *Xiucheng Wang; Peilin Zheng; Honggang Jia; Nan Cheng; Ruijin Sun; Conghao Zhou et al.*

  [Paper](https://arxiv.org/abs/2601.02790) · `submitted 2026-01-06` · `revised same as submission` · `cs.LG`

  ![Method: RadioDiff-Flux](https://img.shields.io/static/v1?label=Method&message=RadioDiff-Flux&color=blue) ![Scope: scientific](https://img.shields.io/static/v1?label=Scope&message=scientific&color=brightgreen) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

</details>

### 🗓 2025

<details open>
<summary><b>2025 · 64 papers</b></summary>

- **[90] CorGi: Contribution-Guided Block-Wise Interval Caching for Training-Free Acceleration of Diffusion Transformers**

  *Yonglak Son; Suhyeok Kim; Seungryong Kim; Young Geun Kim*

  [Paper](https://arxiv.org/abs/2512.24195) · `submitted 2025-12-30` · `revised same as submission` · `cs.CV`

  ![Method: CorGi](https://img.shields.io/static/v1?label=Method&message=CorGi&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[89] ProCache: Constraint-Aware Feature Caching with Selective Computation for Diffusion Transformer Acceleration**

  *Fanpu Cao; Yaofo Chen; Zeng You; Wei Luo*

  [Paper](https://arxiv.org/abs/2512.17298) · `submitted 2025-12-19` · `revised 2026-02-13` · `cs.CV`

  ![Method: ProCache](https://img.shields.io/static/v1?label=Method&message=ProCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[88] No Cache Left Idle: Accelerating diffusion model via Extreme-slimming Caching**

  *Tingyan Wen; Haoyu Li; Yihuang Chen; Xing Zhou; Lifei Zhu; Xueqian Wang*

  [Paper](https://arxiv.org/abs/2512.12604) · `submitted 2025-12-14` · `revised same as submission` · `cs.CV`

  ![Method: ESC](https://img.shields.io/static/v1?label=Method&message=ESC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[87] REST: Diffusion-based Real-time End-to-end Streaming Talking Head Generation via ID-Context Caching and Asynchronous Streaming Distillation**

  *Haotian Wang; Yuzhe Weng; Jun Du; Haoran Xu; Xiaoyan Wu; Shan He et al.*

  [Paper](https://arxiv.org/abs/2512.11229) · `submitted 2025-12-12` · `revised 2026-01-29` · `cs.CV`

  ![Method: REST](https://img.shields.io/static/v1?label=Method&message=REST&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[86] InvarDiff: Cross-Scale Invariance Caching for Accelerated Diffusion Models**

  *Zihao Wu*

  [Paper](https://arxiv.org/abs/2512.05134) · `submitted 2025-11-29` · `revised same as submission` · `cs.CV`

  ![Method: InvarDiff](https://img.shields.io/static/v1?label=Method&message=InvarDiff&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[85] Fast3Dcache: Training-free 3D Geometry Synthesis Acceleration**

  *Mengyu Yang; Yanming Yang; Chenyi Xu; Chenxi Song; Yufan Zuo; Tong Zhao et al.*

  [Paper](https://arxiv.org/abs/2511.22533) · [Code](https://github.com/Westlake-AGI-Lab/Fast3Dcache) · `submitted 2025-11-27` · `revised 2026-03-25` · `cs.CV`

  ![Method: Fast3Dcache](https://img.shields.io/static/v1?label=Method&message=Fast3Dcache&color=blue) ![Scope: 3D](https://img.shields.io/static/v1?label=Scope&message=3D&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[84] H2-Cache: A Novel Hierarchical Dual-Stage Cache for High-Performance Acceleration of Generative Diffusion Models**

  *Mingyu Sung; Il-Min Kim; Sangseok Yun; Jae-Mo Kang*

  [Paper](https://arxiv.org/abs/2510.27171) · [Code](https://github.com/Bluear7878/H2-cache-A-Hierarchical-Dual-Stage-Cache) · `submitted 2025-10-31` · `revised same as submission` · `cs.CV`

  ![Method: H2-Cache](https://img.shields.io/static/v1?label=Method&message=H2-Cache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[83] LeMiCa: Lexicographic Minimax Path Caching for Efficient Diffusion-Based Video Generation**

  *Huanlin Gao; Ping Chen; Fuyuan Shi; Chao Tan; Zhaoxiang Liu; Fang Zhao et al.*

  [Paper](https://arxiv.org/abs/2511.00090) · [Code](https://github.com/UnicomAI/LeMiCa) · `submitted 2025-10-30` · `revised 2025-12-11` · `cs.CV`

  ![Method: LeMiCa](https://img.shields.io/static/v1?label=Method&message=LeMiCa&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[82] A Survey on Cache Methods in Diffusion Models: Toward Efficient Multi-Modal Generation**

  *Jiacheng Liu; Xinyu Wang; Yuqi Lin; Zhikai Wang; Peiru Wang; Peiliang Cai et al.*

  [Paper](https://arxiv.org/abs/2510.19755) · `submitted 2025-10-22` · `revised 2025-11-01` · `cs.LG`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[81] Attention Is All You Need for KV Cache in Diffusion LLMs**

  *Quan Nguyen-Tri; Mukul Ranjan; Zhiqiang Shen*

  [Paper](https://arxiv.org/abs/2510.14973) · `submitted 2025-10-16` · `revised 2025-12-28` · `cs.CL`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[80] Mask Tokens as Prophet: Fine-Grained Cache Eviction for Efficient dLLM Inference**

  *Jianuo Huang; Yaojie Zhang; Yicun Yang; Benhao Huang; Biqing Qi; Dongrui Liu et al.*

  [Paper](https://arxiv.org/abs/2510.09309) · [Code](https://github.com/jianuo-huang/MaskKV) · `submitted 2025-10-10` · `revised same as submission` · `cs.CL`

  ![Method: Mask Tokens as Prophet](https://img.shields.io/static/v1?label=Method&message=Mask+Tokens+as+Prophet&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[79] FreqCa: Accelerating Diffusion Models via Frequency-Aware Caching**

  *Jiacheng Liu; Peiliang Cai; Qinming Zhou; Yuqi Lin; Deyang Kong; Benhao Huang et al.*

  [Paper](https://arxiv.org/abs/2510.08669) · `submitted 2025-10-09` · `revised same as submission` · `cs.LG`

  ![Method: FreqCa](https://img.shields.io/static/v1?label=Method&message=FreqCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[78] Predictive Feature Caching for Training-free Acceleration of Molecular Geometry Generation**

  *Johanna Sommer; John Rachwan; Nils Fleischmann; Stephan Günnemann; Bertrand Charpentier*

  [Paper](https://arxiv.org/abs/2510.04646) · `submitted 2025-10-06` · `revised 2026-06-22` · `cs.LG`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: 3D](https://img.shields.io/static/v1?label=Scope&message=3D&color=brightgreen) ![Scope: scientific](https://img.shields.io/static/v1?label=Scope&message=scientific&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[77] Let Features Decide Their Own Solvers: Hybrid Feature Caching for Diffusion Transformers**

  *Shikang Zheng; Guantao Chen; Qinming Zhou; Yuqi Lin; Lixuan He; Chang Zou et al.*

  [Paper](https://arxiv.org/abs/2510.04188) · `submitted 2025-10-05` · `revised same as submission` · `cs.CV`

  ![Method: HyCa](https://img.shields.io/static/v1?label=Method&message=HyCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[76] d$^2$Cache: Accelerating Diffusion-Based LLMs via Dual Adaptive Caching**

  *Yuchu Jiang; Yue Cai; Xiangzhong Luo; Jiale Fu; Jiarui Wang; Chonghan Liu et al.*

  [Paper](https://arxiv.org/abs/2509.23094) · [Code](https://github.com/Kamichanw/d2Cache) · `submitted 2025-09-27` · `revised 2026-02-16` · `cs.CL`

  ![Method: d2Cache](https://img.shields.io/static/v1?label=Method&message=d2Cache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[75] SpecDiff: Accelerating Diffusion Model Inference with Self-Speculation**

  *Jiayi Pan; Jiaming Xu; Yongkang Zhou; Guohao Dai*

  [Paper](https://arxiv.org/abs/2509.13848) · `submitted 2025-09-17` · `revised 2025-11-22` · `cs.CV`

  ![Method: SpecDiff](https://img.shields.io/static/v1?label=Method&message=SpecDiff&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen)

- **[74] BWCache: Accelerating Video Diffusion Transformers through Block-Wise Caching**

  *Hanshuai Cui; Zhiqing Tang; Zhifei Xu; Zhi Yao; Wenyi Zeng; Weijia Jia*

  [Paper](https://arxiv.org/abs/2509.13789) · `submitted 2025-09-17` · `revised 2026-02-28` · `cs.CV`

  ![Method: BWCache](https://img.shields.io/static/v1?label=Method&message=BWCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[73] SpeCa: Accelerating Diffusion Transformers with Speculative Feature Caching**

  *Jiacheng Liu; Chang Zou; Yuanhuiyi Lyu; Fei Ren; Shaobo Wang; Kaixin Li et al.*

  [Paper](https://arxiv.org/abs/2509.11628) · [Code](https://github.com/Shenyi-Z/Cache4Diffusion) · [DOI](https://doi.org/10.1145/3746027.3755331) · `submitted 2025-09-15` · `revised same as submission` · `cs.LG`

  ![Method: SpeCa](https://img.shields.io/static/v1?label=Method&message=SpeCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[72] Compute Only 16 Tokens in One Timestep: Accelerating Diffusion Transformers with Cluster-Driven Feature Caching**

  *Zhixin Zheng; Xinyu Wang; Chang Zou; Shaobo Wang; Linfeng Zhang*

  [Paper](https://arxiv.org/abs/2509.10312) · [Code](https://github.com/Shenyi-Z/Cache4Diffusion) · `submitted 2025-09-12` · `revised same as submission` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017)

- **[71] DiTReducio: A Training-Free Acceleration for DiT-Based TTS via Progressive Calibration**

  *Yanru Huo; Ziyue Jiang; Zuoli Tang; Qingyang Hong; Zhou Zhao*

  [Paper](https://arxiv.org/abs/2509.09748) · `submitted 2025-09-11` · `revised same as submission` · `cs.SD`

  ![Method: DiTReducio](https://img.shields.io/static/v1?label=Method&message=DiTReducio&color=blue) ![Scope: audio](https://img.shields.io/static/v1?label=Scope&message=audio&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[70] Accelerating Diffusion Transformer-Based Text-to-Speech with Transformer Layer Caching**

  *Siratish Sakpiboonchit*

  [Paper](https://arxiv.org/abs/2509.08696) · `submitted 2025-09-10` · `revised same as submission` · `eess.AS`

  ![Method: TTS Layer Cache](https://img.shields.io/static/v1?label=Method&message=TTS+Layer+Cache&color=blue) ![Scope: audio](https://img.shields.io/static/v1?label=Scope&message=audio&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[69] Reusing Computation in Text-to-Image Diffusion for Efficient Generation of Image Sets**

  *Dale Decatur; Thibault Groueix; Wang Yifan; Rana Hanocka; Vladimir Kim; Matheus Gadelha*

  [Paper](https://arxiv.org/abs/2508.21032) · `submitted 2025-08-28` · `revised same as submission` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen)

- **[68] Attacks on Approximate Caches in Text-to-Image Diffusion Models**

  *Desen Sun; Shuncheng Jie; Sihang Liu*

  [Paper](https://arxiv.org/abs/2508.20424) · `submitted 2025-08-28` · `revised 2026-05-25` · `cs.CR`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[67] ERTACache: Error Rectification and Timesteps Adjustment for Efficient Diffusion**

  *Xurui Peng; Chenqian Yan; Hong Liu; Rui Ma; Fangmin Chen; Xing Wang et al.*

  [Paper](https://arxiv.org/abs/2508.21091) · [Code](https://github.com/bytedance/ERTACache) · `submitted 2025-08-27` · `revised 2026-02-10` · `cs.CV`

  ![Method: ERTACache](https://img.shields.io/static/v1?label=Method&message=ERTACache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

- **[66] Lightning Fast Caching-based Parallel Denoising Prediction for Accelerating Talking Head Generation**

  *Jianzhi Long; Wenhao Sun; Rongcheng Tu; Dacheng Tao*

  [Paper](https://arxiv.org/abs/2509.00052) · `submitted 2025-08-25` · `revised 2026-01-19` · `cs.GR`

  ![Method: LightningCP](https://img.shields.io/static/v1?label=Method&message=LightningCP&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: model output](https://img.shields.io/static/v1?label=Unit&message=model+output&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017)

- **[65] HERO: Hierarchical Extrapolation and Refresh for Efficient World Models**

  *Quanjian Song; Xinyu Wang; Donghao Zhou; Jingyu Lin; Cunjian Chen; Yue Ma*

  [Paper](https://arxiv.org/abs/2508.17588) · `submitted 2025-08-25` · `revised 2026-05-14` · `cs.CV`

  ![Method: HERO](https://img.shields.io/static/v1?label=Method&message=HERO&color=blue) ![Scope: world model](https://img.shields.io/static/v1?label=Scope&message=world+model&color=brightgreen) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2)

- **[64] DiCache: Let Diffusion Model Determine Its Own Cache**

  *Jiazi Bu; Pengyang Ling; Yujie Zhou; Yibin Wang; Yuhang Zang; Dahua Lin et al.*

  [Paper](https://arxiv.org/abs/2508.17356) · [Code](https://github.com/Bujiazi/DiCache) · `submitted 2025-08-24` · `revised 2025-10-02` · `cs.CV`

  ![Method: DiCache](https://img.shields.io/static/v1?label=Method&message=DiCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[63] HiCache: A Plug-in Scaled-Hermite Upgrade for Taylor-Style Cache-then-Forecast Diffusion Acceleration**

  *Liang Feng; Shikang Zheng; Jiacheng Liu; Yuqi Lin; Qinming Zhou; Peiliang Cai et al.*

  [Paper](https://arxiv.org/abs/2508.16984) · [Code](https://github.com/fenglang918/HiCache) · `submitted 2025-08-23` · `revised 2026-01-26` · `cs.CV`

  ![Method: HiCache](https://img.shields.io/static/v1?label=Method&message=HiCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

  - **HiCache++** *(software; not a paper)* — Dynamic Mode Decomposition / Prony exponential feature forecasting with PyPI packaging and flow-matching 3D integrations for Hunyuan3D, SAM 3D, and TRELLIS. Its current results show a domain split: DMD performs best on the tested flow-matching 3D generators, while polynomial Taylor/Hermite bases remain preferable on DiT-XL/2 ImageNet-256.

    [GitHub](https://github.com/Archerkattri/hicache-plus-plus) · [PyPI](https://pypi.org/project/hicache-pp/) · [Zenodo DOI](https://doi.org/10.5281/zenodo.21122835) · [Preprint](https://doi.org/10.31224/7309)

    ![Version: 1.2.1](https://img.shields.io/static/v1?label=Version&message=1.2.1&color=informational) ![Basis: DMD / Prony](https://img.shields.io/static/v1?label=Basis&message=DMD+%2F+Prony&color=8a2be2) ![Scope: 3D generation](https://img.shields.io/static/v1?label=Scope&message=3D+generation&color=brightgreen) ![License: MIT](https://img.shields.io/static/v1?label=License&message=MIT&color=6c757d)

    <sub>Maintainer: Krishi Attri · Release: 2026-07-02 · Software DOI: 10.5281/zenodo.21122835</sub>

- **[62] OmniCache: A Trajectory-Oriented Global Perspective on Training-Free Cache Reuse for Diffusion Transformer Models**

  *Huanpeng Chu; Wei Wu; Guanyu Fen; Yutao Zhang*

  [Paper](https://arxiv.org/abs/2508.16212) · `submitted 2025-08-22` · `revised 2025-08-25` · `cs.CV`

  ![Method: OmniCache](https://img.shields.io/static/v1?label=Method&message=OmniCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[61] Forecast then Calibrate: Feature Caching as ODE for Efficient Diffusion Transformers**

  *Shikang Zheng; Liang Feng; Xinyu Wang; Qinming Zhou; Peiliang Cai; Chang Zou et al.*

  [Paper](https://arxiv.org/abs/2508.16211) · [Code](https://github.com/Shenyi-Z/Cache4Diffusion) · `submitted 2025-08-22` · `revised same as submission` · `cs.CV`

  ![Method: Forecast then Calibrate](https://img.shields.io/static/v1?label=Method&message=Forecast+then+Calibrate&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[60] Adaptive Hybrid Caching for Efficient Text-to-Video Diffusion Model Acceleration**

  *Yuanxin Wei; Lansong Diao; Bujiao Chen; Shenggan Cheng; Zhengping Qian; Wenyuan Yu et al.*

  [Paper](https://arxiv.org/abs/2508.12691) · `submitted 2025-08-18` · `revised 2026-02-26` · `cs.GR`

  ![Method: MixCache](https://img.shields.io/static/v1?label=Method&message=MixCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[59] TaoCache: Structure-Maintained Video Generation Acceleration**

  *Zhentao Fan; Zongzuo Wang; Weiwei Zhang*

  [Paper](https://arxiv.org/abs/2508.08978) · `submitted 2025-08-12` · `revised same as submission` · `cs.CV`

  ![Method: TaoCache](https://img.shields.io/static/v1?label=Method&message=TaoCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[58] Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction**

  *Yuerong Song; Xiaoran Liu; Ruixiao Li; Zhigeng Liu; Zengfeng Huang; Qipeng Guo et al.*

  [Paper](https://arxiv.org/abs/2508.02558) · [Code](https://github.com/OpenMOSS/Sparse-dLLM) · `submitted 2025-08-04` · `revised 2025-11-05` · `cs.CL`

  ![Method: Sparse-dLLM](https://img.shields.io/static/v1?label=Method&message=Sparse-dLLM&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[57] Sortblock: Similarity-Aware Feature Reuse for Diffusion Model**

  *Hanqi Chen; Xu Zhang; Xiaoliu Guan; Lielin Jiang; Guanzhong Wang; Zeyu Chen et al.*

  [Paper](https://arxiv.org/abs/2508.00412) · `submitted 2025-08-01` · `revised 2026-01-07` · `cs.CV`

  ![Method: Sortblock](https://img.shields.io/static/v1?label=Method&message=Sortblock&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017)

- **[56] Less is Enough: Training-Free Video Diffusion Acceleration via Runtime-Adaptive Caching**

  *Xin Zhou; Dingkang Liang; Kaijin Chen; Tianrui Feng; Xiwu Chen; Hongkai Lin et al.*

  [Paper](https://arxiv.org/abs/2507.02860) · [Code](https://github.com/H-EmbodVis/EasyCache) · `submitted 2025-07-03` · `revised same as submission` · `cs.CV`

  ![Method: Less is Enough](https://img.shields.io/static/v1?label=Method&message=Less+is+Enough&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[55] Evolutionary Caching to Accelerate Your Off-the-Shelf Diffusion Model**

  *Anirud Aggarwal; Abhinav Shrivastava; Matthew Gwilliam*

  [Paper](https://arxiv.org/abs/2506.15682) · [Code](https://github.com/aniaggarwal/ecad) · `submitted 2025-06-18` · `revised 2026-03-02` · `cs.CV`

  ![Method: ECAD](https://img.shields.io/static/v1?label=Method&message=ECAD&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: budget/search](https://img.shields.io/static/v1?label=Policy&message=budget%2Fsearch&color=d4a017)

- **[54] Block-wise Adaptive Caching for Accelerating Diffusion Policy**

  *Kangye Ji; Yuan Meng; Hanyun Cui; Ye Li; Jianbo Zhou; Shengjia Hua et al.*

  [Paper](https://arxiv.org/abs/2506.13456) · `submitted 2025-06-16` · `revised 2026-05-13` · `cs.AI`

  ![Method: BACache](https://img.shields.io/static/v1?label=Method&message=BACache&color=blue) ![Scope: policy](https://img.shields.io/static/v1?label=Scope&message=policy&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[53] ReFrame: Layer Caching for Accelerated Inference in Real-Time Rendering**

  *Lufei Liu; Tor M. Aamodt*

  [Paper](https://arxiv.org/abs/2506.13814) · `submitted 2025-06-14` · `revised same as submission` · `cs.GR`

  ![Method: ReFrame](https://img.shields.io/static/v1?label=Method&message=ReFrame&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[52] MagCache: Fast Video Generation with Magnitude-Aware Cache**

  *Zehong Ma; Longhui Wei; Feng Wang; Shiliang Zhang; Qi Tian*

  [Paper](https://arxiv.org/abs/2506.09045) · [Code](https://github.com/Zehong-Ma/MagCache) · `submitted 2025-06-10` · `revised 2025-11-05` · `cs.CV`

  ![Method: MagCache](https://img.shields.io/static/v1?label=Method&message=MagCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: magnitude-aware](https://img.shields.io/static/v1?label=Policy&message=magnitude-aware&color=d4a017)

  <sub>Published reference: In Proceedings of NeurIPS 2025</sub>

- **[51] Chipmunk: Training-Free Acceleration of Diffusion Transformers with Dynamic Column-Sparse Deltas**

  *Austin Silveria; Soham V. Govande; Daniel Y. Fu*

  [Paper](https://arxiv.org/abs/2506.03275) · [Code](https://github.com/sandyresearch/chipmunk) · `submitted 2025-06-03` · `revised same as submission` · `cs.CV`

  ![Method: Chipmunk](https://img.shields.io/static/v1?label=Method&message=Chipmunk&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: delta reuse](https://img.shields.io/static/v1?label=Reuse&message=delta+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[50] Foresight: Adaptive Layer Reuse for Accelerated and High-Quality Text-to-Video Generation**

  *Muhammad Adnan; Nithesh Kurella; Akhil Arunkumar; Prashant J. Nair*

  [Paper](https://arxiv.org/abs/2506.00329) · [Code](https://github.com/STAR-Laboratory/foresight) · `submitted 2025-05-31` · `revised 2025-09-22` · `cs.LG`

  ![Method: Foresight](https://img.shields.io/static/v1?label=Method&message=Foresight&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[49] Fast-dLLM: Training-free Acceleration of Diffusion LLM by Enabling KV Cache and Parallel Decoding**

  *Chengyue Wu; Hao Zhang; Shuchen Xue; Zhijian Liu; Shizhe Diao; Ligeng Zhu et al.*

  [Paper](https://arxiv.org/abs/2505.22618) · `submitted 2025-05-28` · `revised 2025-07-03` · `cs.CL`

  ![Method: Fast-dLLM](https://img.shields.io/static/v1?label=Method&message=Fast-dLLM&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[48] RainFusion: Adaptive Video Generation Acceleration via Multi-Dimensional Visual Redundancy**

  *Aiyue Chen; Bin Dong; Jingru Li; Jing Lin; Kun Tian; Yiwu Yao et al.*

  [Paper](https://arxiv.org/abs/2505.21036) · `submitted 2025-05-27` · `revised 2025-06-09` · `cs.CV`

  ![Method: RainFusion](https://img.shields.io/static/v1?label=Method&message=RainFusion&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[47] InstGenIE: Generative Image Editing Made Efficient with Mask-aware Caching and Scheduling**

  *Xiaoxiao Jiang; Suyi Li; Lingyun Yang; Tianyu Feng; Zhipeng Di; Weiyi Lu et al.*

  [Paper](https://arxiv.org/abs/2505.20600) · `submitted 2025-05-27` · `revised same as submission` · `cs.DC`

  ![Method: InstGenIE](https://img.shields.io/static/v1?label=Method&message=InstGenIE&color=blue) ![Scope: editing](https://img.shields.io/static/v1?label=Scope&message=editing&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[46] FlashDLM: Accelerating Diffusion Language Model Inference via Efficient KV Caching and Guided Diffusion**

  *Zhanqiu Hu; Jian Meng; Yash Akhauri; Mohamed S. Abdelfattah; Jae-sun Seo; Zhiru Zhang et al.*

  [Paper](https://arxiv.org/abs/2505.21467) · `submitted 2025-05-27` · `revised 2025-10-09` · `cs.CL`

  ![Method: FlashDLM](https://img.shields.io/static/v1?label=Method&message=FlashDLM&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[45] FastCache: Fast Caching for Diffusion Transformer Through Learnable Linear Approximation**

  *Dong Liu; Yanxuan Yu; Jiayi Zhang; Yifan Li; Ben Lengerich; Ying Nian Wu*

  [Paper](https://arxiv.org/abs/2505.20353) · [Code](https://github.com/NoakLiu/FastCache-xDiT) · `submitted 2025-05-26` · `revised 2026-03-27` · `cs.LG`

  ![Method: FastCache](https://img.shields.io/static/v1?label=Method&message=FastCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[44] dKV-Cache: The Cache for Diffusion Language Models**

  *Xinyin Ma; Runpeng Yu; Gongfan Fang; Xinchao Wang*

  [Paper](https://arxiv.org/abs/2505.15781) · `submitted 2025-05-21` · `revised same as submission` · `cs.CL`

  ![Method: dKV-Cache](https://img.shields.io/static/v1?label=Method&message=dKV-Cache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[43] Communication-Efficient Diffusion Denoising Parallelization via Reuse-then-Predict Mechanism**

  *Kunyun Wang; Bohan Li; Kai Yu; Minyi Guo; Jieru Zhao*

  [Paper](https://arxiv.org/abs/2505.14741) · `submitted 2025-05-20` · `revised 2025-10-13` · `cs.LG`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[42] CacheFlow: Fast Human Motion Prediction by Cached Normalizing Flow**

  *Takahiro Maeda; Jinkun Cao; Norimichi Ukita; Kris Kitani*

  [Paper](https://arxiv.org/abs/2505.13140) · [Code](https://github.com/meaten/CacheFlow) · `submitted 2025-05-19` · `revised 2026-01-30` · `cs.CV`

  ![Method: CacheFlow](https://img.shields.io/static/v1?label=Method&message=CacheFlow&color=blue) ![Scope: motion](https://img.shields.io/static/v1?label=Scope&message=motion&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

  <sub>Published reference: Transactions on Machine Learning Research, 2026</sub>

- **[41] dLLM-Cache: Accelerating Diffusion Large Language Models with Adaptive Caching**

  *Zhiyuan Liu; Yicun Yang; Yaojie Zhang; Junjie Chen; Chang Zou; Qingyan Wei et al.*

  [Paper](https://arxiv.org/abs/2506.06295) · [Code](https://github.com/maomaocun/dLLM-cache) · `submitted 2025-05-17` · `revised 2026-06-06` · `cs.LG`

  ![Method: dLLM-Cache](https://img.shields.io/static/v1?label=Method&message=dLLM-Cache&color=blue) ![Scope: diffusion LLM](https://img.shields.io/static/v1?label=Scope&message=diffusion+LLM&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[40] Accelerating Diffusion Transformer via Increment-Calibrated Caching with Channel-Aware Singular Value Decomposition**

  *Zhiyuan Chen; Keyi Li; Yifan Jia; Le Ye; Yufei Ma*

  [Paper](https://arxiv.org/abs/2505.05829) · [Code](https://github.com/ccccczzy/icc) · `submitted 2025-05-09` · `revised same as submission` · `cs.CV`

  ![Method: ICC](https://img.shields.io/static/v1?label=Method&message=ICC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: calibration/correction](https://img.shields.io/static/v1?label=Reuse&message=calibration%2Fcorrection&color=8a2be2) ![Reuse: delta reuse](https://img.shields.io/static/v1?label=Reuse&message=delta+reuse&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[39] AB-Cache: Training-Free Acceleration of Diffusion Models via Adams-Bashforth Cached Feature Reuse**

  *Zichao Yu; Zhen Zou; Guojiang Shao; Chengwei Zhang; Shengze Xu; Jie Huang et al.*

  [Paper](https://arxiv.org/abs/2504.10540) · `submitted 2025-04-13` · `revised same as submission` · `stat.ML`

  ![Method: AB-Cache](https://img.shields.io/static/v1?label=Method&message=AB-Cache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[38] Model Reveals What to Cache: Profiling-Based Feature Reuse for Video Diffusion Models**

  *Xuran Ma; Yexin Liu; Yaofu Liu; Xianfeng Wu; Mingzhe Zheng; Zihao Wang et al.*

  [Paper](https://arxiv.org/abs/2504.03140) · [Code](https://github.com/GeekGuru123/ProfilingDiT) · `submitted 2025-04-04` · `revised 2025-07-26` · `cs.CV`

  ![Method: ProfilingDiT](https://img.shields.io/static/v1?label=Method&message=ProfilingDiT&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[37] BlockDance: Reuse Structurally Similar Spatio-Temporal Features to Accelerate Diffusion Transformers**

  *Hui Zhang; Tingwei Gao; Jie Shao; Zuxuan Wu*

  [Paper](https://arxiv.org/abs/2503.15927) · `submitted 2025-03-20` · `revised same as submission` · `cs.CV`

  ![Method: BlockDance](https://img.shields.io/static/v1?label=Method&message=BlockDance&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[36] MoDM: Efficient Serving for Image Generation via Mixture-of-Diffusion Models**

  *Yuchen Xia; Divyam Sharma; Yichao Yuan; Souvik Kundu; Nishil Talati*

  [Paper](https://arxiv.org/abs/2503.11972) · [Code](https://github.com/stsxxx/MoDM) · `submitted 2025-03-15` · `revised 2025-08-02` · `cs.DC`

  ![Method: MoDM](https://img.shields.io/static/v1?label=Method&message=MoDM&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[35] From Reusing to Forecasting: Accelerating Diffusion Models with TaylorSeers**

  *Jiacheng Liu; Chang Zou; Yuanhuiyi Lyu; Junjie Chen; Linfeng Zhang*

  [Paper](https://arxiv.org/abs/2503.06923) · [Code](https://github.com/Shenyi-Z/TaylorSeer) · `submitted 2025-03-10` · `revised 2025-08-11` · `cs.CV`

  ![Method: From Reusing to Forecasting](https://img.shields.io/static/v1?label=Method&message=From+Reusing+to+Forecasting&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: forecasting](https://img.shields.io/static/v1?label=Reuse&message=forecasting&color=8a2be2)

- **[34] FEB-Cache: Frequency-Guided Exposure Bias Reduction for Enhancing Diffusion Transformer Caching**

  *Zhen Zou; Feng Zhao*

  [Paper](https://arxiv.org/abs/2503.07120) · [Code](https://github.com/aSleepyTree/EB-Cache) · `submitted 2025-03-10` · `revised 2025-10-06` · `cs.CV`

  ![Method: FEB-Cache](https://img.shields.io/static/v1?label=Method&message=FEB-Cache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[33] QuantCache: Adaptive Importance-Guided Quantization with Hierarchical Latent and Layer Caching for Video Generation**

  *Junyi Wu; Zhiteng Li; Zheng Hui; Yulun Zhang; Linghe Kong; Xiaokang Yang*

  [Paper](https://arxiv.org/abs/2503.06545) · [Code](https://github.com/JunyiWuCode/QuantCache) · `submitted 2025-03-09` · `revised same as submission` · `cs.CV`

  ![Method: QuantCache](https://img.shields.io/static/v1?label=Method&message=QuantCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Unit: latent](https://img.shields.io/static/v1?label=Unit&message=latent&color=orange) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

- **[32] Accelerating Diffusion Transformer via Gradient-Optimized Cache**

  *Junxiang Qiu; Lin Liu; Shuo Wang; Jinda Lu; Kezhou Chen; Yanbin Hao*

  [Paper](https://arxiv.org/abs/2503.05156) · [Code](https://github.com/qiujx0520/GOC_ICCV2025.git) · `submitted 2025-03-07` · `revised 2025-07-18` · `cs.CV`

  ![Method: GOC](https://img.shields.io/static/v1?label=Method&message=GOC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

  <sub>Published reference: ICCV 2025</sub>

- **[31] Q&C: When Quantization Meets Cache in Efficient Image Generation**

  *Xin Ding; Xin Li; Haotong Qin; Zhibo Chen*

  [Paper](https://arxiv.org/abs/2503.02508) · [Code](https://github.com/xinding-sys/Quant-Cache) · `submitted 2025-03-04` · `revised same as submission` · `cs.CV`

  ![Method: Q&C](https://img.shields.io/static/v1?label=Method&message=Q%26C&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[30] CacheQuant: Comprehensively Accelerated Diffusion Models**

  *Xuewen Liu; Zhikai Li; Qingyi Gu*

  [Paper](https://arxiv.org/abs/2503.01323) · [Code](https://github.com/BienLuky/CacheQuant) · `submitted 2025-03-03` · `revised same as submission` · `cs.CV`

  ![Method: CacheQuant](https://img.shields.io/static/v1?label=Method&message=CacheQuant&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[29] UniCP: A Unified Caching and Pruning Framework for Efficient Video Generation**

  *Wenzhang Sun; Qirui Hou; Donglin Di; Jiahui Yang; Yongjia Ma; Jianxun Cui*

  [Paper](https://arxiv.org/abs/2502.04393) · `submitted 2025-02-06` · `revised same as submission` · `cs.CV`

  ![Method: UniCP](https://img.shields.io/static/v1?label=Method&message=UniCP&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[28] Accelerating Diffusion Transformer via Error-Optimized Cache**

  *Junxiang Qiu; Shuo Wang; Jinda Lu; Lin Liu; Houcheng Jiang; Xingyu Zhu et al.*

  [Paper](https://arxiv.org/abs/2501.19243) · [Code](https://github.com/qiujx0520/EOC_MM2025.git) · `submitted 2025-01-31` · `revised 2025-07-18` · `cs.CV`

  ![Method: EOC](https://img.shields.io/static/v1?label=Method&message=EOC&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: error/sensitivity-aware](https://img.shields.io/static/v1?label=Policy&message=error%2Fsensitivity-aware&color=d4a017)

  <sub>Published reference: ACM MM 2025</sub>

- **[27] Cached Adaptive Token Merging: Dynamic Token Reduction and Redundant Computation Elimination in Diffusion Model**

  *Omid Saghatchian; Atiyeh Gh. Moghadam; Ahmad Nickabadi*

  [Paper](https://arxiv.org/abs/2501.00946) · `submitted 2025-01-01` · `revised same as submission` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: adaptive](https://img.shields.io/static/v1?label=Policy&message=adaptive&color=d4a017)

</details>

### 🗓 2024

<details>
<summary><b>2024 · 20 papers</b></summary>

- **[26] Token Pruning for Caching Better: 9 Times Acceleration on Stable Diffusion for Free**

  *Evelyn Zhang; Bang Xiao; Jiayi Tang; Qianli Ma; Chang Zou; Xuefei Ning et al.*

  [Paper](https://arxiv.org/abs/2501.00375) · `submitted 2024-12-31` · `revised same as submission` · `cs.CV`

  ![Method: —](https://img.shields.io/static/v1?label=Method&message=%E2%80%94&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[25] Rethinking Token-wise Feature Caching: Accelerating Diffusion Transformers with Dual Feature Caching**

  *Chang Zou; Evelyn Zhang; Runlin Guo; Haohang Xu; Conghui He; Xuming Hu et al.*

  [Paper](https://arxiv.org/abs/2412.18911) · [Code](https://github.com/Shenyi-Z/DuCa) · `submitted 2024-12-25` · `revised 2025-11-18` · `cs.LG`

  ![Method: DuCa](https://img.shields.io/static/v1?label=Method&message=DuCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[24] FlexCache: Flexible Approximate Cache System for Video Diffusion**

  *Desen Sun; Henry Tian; Tim Lu; Sihang Liu*

  [Paper](https://arxiv.org/abs/2501.04012) · `submitted 2024-12-18` · `revised same as submission` · `cs.MM`

  ![Method: FlexCache](https://img.shields.io/static/v1?label=Method&message=FlexCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[23] LazyDiT: Lazy Learning for the Acceleration of Diffusion Transformers**

  *Xuan Shen; Zhao Song; Yufa Zhou; Bo Chen; Yanyu Li; Yifan Gong et al.*

  [Paper](https://arxiv.org/abs/2412.12444) · [Code](https://github.com/shawnricecake/lazydit) · `submitted 2024-12-17` · `revised 2025-03-21` · `cs.LG`

  ![Method: LazyDiT](https://img.shields.io/static/v1?label=Method&message=LazyDiT&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen)

- **[22] Timestep Embedding Tells: It's Time to Cache for Video Diffusion Model**

  *Feng Liu; Shiwei Zhang; Xiaofeng Wang; Yujie Wei; Haonan Qiu; Yuzhong Zhao et al.*

  [Paper](https://arxiv.org/abs/2411.19108) · [Code](https://github.com/LiewFeng/TeaCache) · `submitted 2024-11-28` · `revised 2025-03-18` · `cs.CV`

  ![Method: Timestep Embedding Tells](https://img.shields.io/static/v1?label=Method&message=Timestep+Embedding+Tells&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: step](https://img.shields.io/static/v1?label=Unit&message=step&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[21] Towards Stabilized and Efficient Diffusion Transformers through Long-Skip-Connections with Spectral Constraints**

  *Guanjie Chen; Xinyu Zhao; Yucheng Zhou; Xiaoye Qu; Tianlong Chen; Yu Cheng*

  [Paper](https://arxiv.org/abs/2411.17616) · [Code](https://github.com/OpenSparseLLMs/Skip-DiT) · `submitted 2024-11-26` · `revised 2026-02-07` · `cs.CV`

  ![Method: SkipCache](https://img.shields.io/static/v1?label=Method&message=SkipCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: frequency-aware](https://img.shields.io/static/v1?label=Policy&message=frequency-aware&color=d4a017)

- **[20] Ca2-VDM: Efficient Autoregressive Video Diffusion Model with Causal Generation and Cache Sharing**

  *Kaifeng Gao; Jiaxin Shi; Hanwang Zhang; Chunping Wang; Jun Xiao; Long Chen*

  [Paper](https://arxiv.org/abs/2411.16375) · [Code](https://github.com/Dawn-LX/CausalCache-VDM) · `submitted 2024-11-25` · `revised 2025-05-21` · `cs.CV`

  ![Method: Ca2-VDM](https://img.shields.io/static/v1?label=Method&message=Ca2-VDM&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[19] SmoothCache: A Universal Inference Acceleration Technique for Diffusion Transformers**

  *Joseph Liu; Joshua Geddes; Ziyu Guo; Haomiao Jiang; Mahesh Kumar Nandwana*

  [Paper](https://arxiv.org/abs/2411.10510) · [Code](https://github.com/Roblox/SmoothCache) · `submitted 2024-11-15` · `revised 2025-05-21` · `cs.LG`

  ![Method: SmoothCache](https://img.shields.io/static/v1?label=Method&message=SmoothCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[18] FasterCache: Training-Free Video Diffusion Model Acceleration with High Quality**

  *Zhengyao Lv; Chenyang Si; Junhao Song; Zhenyu Yang; Yu Qiao; Ziwei Liu et al.*

  [Paper](https://arxiv.org/abs/2410.19355) · [Code](https://github.com/Vchitect/FasterCache) · `submitted 2024-10-25` · `revised 2025-03-12` · `cs.CV`

  ![Method: FasterCache](https://img.shields.io/static/v1?label=Method&message=FasterCache&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[17] Accelerating Diffusion Transformers with Token-wise Feature Caching**

  *Chang Zou; Xuyang Liu; Ting Liu; Siteng Huang; Linfeng Zhang*

  [Paper](https://arxiv.org/abs/2410.05317) · [Code](https://github.com/Shenyi-Z/ToCa) · `submitted 2024-10-05` · `revised 2025-02-19` · `cs.LG`

  ![Method: ToCa](https://img.shields.io/static/v1?label=Method&message=ToCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[16] HarmoniCa: Harmonizing Training and Inference for Better Feature Caching in Diffusion Transformer Acceleration**

  *Yushi Huang; Zining Wang; Ruihao Gong; Jing Liu; Xinjie Zhang; Jinyang Guo et al.*

  [Paper](https://arxiv.org/abs/2410.01723) · [Code](https://github.com/ModelTC/HarmoniCa) · `submitted 2024-10-02` · `revised 2025-05-31` · `cs.CV`

  ![Method: HarmoniCa](https://img.shields.io/static/v1?label=Method&message=HarmoniCa&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[15] Token Caching for Diffusion Transformer Acceleration**

  *Jinming Lou; Wenyang Luo; Yufan Liu; Bing Li; Xinmiao Ding; Weiming Hu et al.*

  [Paper](https://arxiv.org/abs/2409.18523) · `submitted 2024-09-27` · `revised 2026-01-27` · `cs.LG`

  ![Method: TokenCache](https://img.shields.io/static/v1?label=Method&message=TokenCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: token](https://img.shields.io/static/v1?label=Unit&message=token&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[14] Real-Time Video Generation with Pyramid Attention Broadcast**

  *Xuanlei Zhao; Xiaolong Jin; Kai Wang; Yang You*

  [Paper](https://arxiv.org/abs/2408.12588) · [Code](https://github.com/NUS-HPC-AI-Lab/OpenDiT) · `submitted 2024-08-22` · `revised 2025-02-27` · `cs.CV`

  ![Method: PAB](https://img.shields.io/static/v1?label=Method&message=PAB&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[13] Faster Image2Video Generation: A Closer Look at CLIP Image Embedding's Impact on Spatio-Temporal Cross-Attentions**

  *Ashkan Taghipour; Morteza Ghahremani; Mohammed Bennamoun; Aref Miri Rekavandi; Zinuo Li; Hamid Laga et al.*

  [Paper](https://arxiv.org/abs/2407.19205) · `submitted 2024-07-27` · `revised same as submission` · `cs.CV`

  ![Method: VCUT](https://img.shields.io/static/v1?label=Method&message=VCUT&color=blue) ![Scope: video](https://img.shields.io/static/v1?label=Scope&message=video&color=brightgreen) ![Unit: attention/KV](https://img.shields.io/static/v1?label=Unit&message=attention%2FKV&color=orange)

- **[12] FORA: Fast-Forward Caching in Diffusion Transformer Acceleration**

  *Pratheba Selvaraju; Tianyu Ding; Tianyi Chen; Ilya Zharkov; Luming Liang*

  [Paper](https://arxiv.org/abs/2407.01425) · [Code](https://github.com/prathebaselva/FORA) · `submitted 2024-07-01` · `revised same as submission` · `cs.CV`

  ![Method: FORA](https://img.shields.io/static/v1?label=Method&message=FORA&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[11] DiTFastAttn: Attention Compression for Diffusion Transformer Models**

  *Zhihang Yuan; Hanling Zhang; Pu Lu; Xuefei Ning; Linfeng Zhang; Tianchen Zhao et al.*

  [Paper](https://arxiv.org/abs/2406.08552) · [Code](https://github.com/thu-nics/DiTFastAttn) · `submitted 2024-06-12` · `revised 2024-10-18` · `cs.CV`

  ![Method: DiTFastAttn](https://img.shields.io/static/v1?label=Method&message=DiTFastAttn&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: compression](https://img.shields.io/static/v1?label=Reuse&message=compression&color=8a2be2)

- **[10] Learning-to-Cache: Accelerating Diffusion Transformer via Layer Caching**

  *Xinyin Ma; Gongfan Fang; Michael Bi Mi; Xinchao Wang*

  [Paper](https://arxiv.org/abs/2406.01733) · [Code](https://github.com/horseee/learning-to-cache) · `submitted 2024-06-03` · `revised 2024-11-16` · `cs.LG`

  ![Method: Learning-to-Cache](https://img.shields.io/static/v1?label=Method&message=Learning-to-Cache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: learned approximation](https://img.shields.io/static/v1?label=Reuse&message=learned+approximation&color=8a2be2) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: learned](https://img.shields.io/static/v1?label=Training&message=learned&color=6c757d)

- **[9] $Δ$-DiT: A Training-Free Acceleration Method Tailored for Diffusion Transformers**

  *Pengtao Chen; Mingzhu Shen; Peng Ye; Jianjian Cao; Chongjun Tu; Christos-Savvas Bouganis et al.*

  [Paper](https://arxiv.org/abs/2406.01125) · `submitted 2024-06-03` · `revised same as submission` · `cs.CV`

  ![Method: Δ-DiT](https://img.shields.io/static/v1?label=Method&message=%CE%94-DiT&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[8] Hash3D: Training-free Acceleration for 3D Generation**

  *Xingyi Yang; Xinchao Wang*

  [Paper](https://arxiv.org/abs/2404.06091) · [Code](https://github.com/Adamdad/hash3D) · `submitted 2024-04-09` · `revised same as submission` · `cs.CV`

  ![Method: Hash3D](https://img.shields.io/static/v1?label=Method&message=Hash3D&color=blue) ![Scope: 3D](https://img.shields.io/static/v1?label=Scope&message=3D&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: similarity/geometry-aware](https://img.shields.io/static/v1?label=Policy&message=similarity%2Fgeometry-aware&color=d4a017) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[7] Faster Diffusion via Temporal Attention Decomposition**

  *Haozhe Liu; Wentian Zhang; Jinheng Xie; Francesco Faccio; Mengmeng Xu; Tao Xiang et al.*

  [Paper](https://arxiv.org/abs/2404.02747) · [Code](https://github.com/HaozheLiu-ST/T-GATE) · `submitted 2024-04-03` · `revised 2025-02-26` · `cs.CV`

  ![Method: T-GATE](https://img.shields.io/static/v1?label=Method&message=T-GATE&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen)

</details>

### 🗓 2023

<details>
<summary><b>2023 · 6 papers</b></summary>

- **[6] Faster Diffusion: Rethinking the Role of the Encoder for Diffusion Model Inference**

  *Senmao Li; Taihang Hu; Joost van de Weijer; Fahad Shahbaz Khan; Tao Liu; Linxuan Li et al.*

  [Paper](https://arxiv.org/abs/2312.09608) · [Code](https://github.com/hutaiHang/Faster-Diffusion) · `submitted 2023-12-15` · `revised 2024-10-15` · `cs.CV`

  ![Method: FasterDiffusion](https://img.shields.io/static/v1?label=Method&message=FasterDiffusion&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen)

- **[5] Approximate Caching for Efficiently Serving Diffusion Models**

  *Shubham Agarwal; Subrata Mitra; Sarthak Chakraborty; Srikrishna Karanam; Koyel Mukherjee; Shiv Saini*

  [Paper](https://arxiv.org/abs/2312.04429) · `submitted 2023-12-07` · `revised same as submission` · `cs.CV`

  ![Method: Approximate Caching](https://img.shields.io/static/v1?label=Method&message=Approximate+Caching&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Policy: system-aware](https://img.shields.io/static/v1?label=Policy&message=system-aware&color=d4a017) ![Training: system](https://img.shields.io/static/v1?label=Training&message=system&color=6c757d)

- **[4] FRDiff : Feature Reuse for Universal Training-free Acceleration of Diffusion Models**

  *Junhyuk So; Jungwon Lee; Eunhyeok Park*

  [Paper](https://arxiv.org/abs/2312.03517) · [Code](https://github.com/Jungwon-Lee/FRDiff) · `submitted 2023-12-06` · `revised 2024-09-02` · `cs.CV`

  ![Method: FRDiff](https://img.shields.io/static/v1?label=Method&message=FRDiff&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: feature](https://img.shields.io/static/v1?label=Unit&message=feature&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2) ![Training: training-free](https://img.shields.io/static/v1?label=Training&message=training-free&color=success)

- **[3] Cache Me if You Can: Accelerating Diffusion Models through Block Caching**

  *Felix Wimbauer; Bichen Wu; Edgar Schoenfeld; Xiaoliang Dai; Ji Hou; Zijian He et al.*

  [Paper](https://arxiv.org/abs/2312.03209) · `submitted 2023-12-06` · `revised 2024-01-12` · `cs.CV`

  ![Method: Block Caching](https://img.shields.io/static/v1?label=Method&message=Block+Caching&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Unit: block/layer](https://img.shields.io/static/v1?label=Unit&message=block%2Flayer&color=orange) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[2] DeepCache: Accelerating Diffusion Models for Free**

  *Xinyin Ma; Gongfan Fang; Xinchao Wang*

  [Paper](https://arxiv.org/abs/2312.00858) · [Code](https://github.com/horseee/DeepCache) · `submitted 2023-12-01` · `revised 2023-12-07` · `cs.CV`

  ![Method: DeepCache](https://img.shields.io/static/v1?label=Method&message=DeepCache&color=blue) ![Scope: image](https://img.shields.io/static/v1?label=Scope&message=image&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

- **[1] Accelerating Text-to-Image Editing via Cache-Enabled Sparse Diffusion Inference**

  *Zihao Yu; Haoyang Li; Fangcheng Fu; Xupeng Miao; Bin Cui*

  [Paper](https://arxiv.org/abs/2305.17423) · [Code](https://github.com/Hankpipi/diffusers-hetu) · `submitted 2023-05-27` · `revised 2024-01-04` · `cs.CV`

  ![Method: FISEdit](https://img.shields.io/static/v1?label=Method&message=FISEdit&color=blue) ![Scope: editing](https://img.shields.io/static/v1?label=Scope&message=editing&color=brightgreen) ![Reuse: direct reuse](https://img.shields.io/static/v1?label=Reuse&message=direct+reuse&color=8a2be2)

</details>

## 🤝 Contributing

Please read [`CONTRIBUTING.md`](CONTRIBUTING.md). New entries need a public primary source and complete taxonomy fields.

## 🙏 Acknowledgments

Maintained by EPIC Lab at Shanghai Jiao Tong University. Corrections and contributions are welcome through issues and pull requests.
