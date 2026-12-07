# Tarot resources: an exploratory map

A first sweep of what exists around tarot: data, texts, images, AI models, code, reading devices, and the neighbouring systems that help cross meanings. Tarot comes first, then the Spanish deck and ordinary playing-card cartomancy, then anything tangential that seemed useful.

Swept on 2026-12-07 across GitHub, Hugging Face, Roboflow, museum and library collections, Project Gutenberg, Wikisource, archive.org and the academic web. There are **112 entries**. The same list is in [`catalogo.json`](./catalogo.json), with one object per resource (`section`, `kind`, `license`, `flag`, `languages`, `note`, `relates_to`).

> **How to read the license flags**
> 🟢 public domain / CC0, reuse freely · 🔵 open license, keep the attribution or notice · 🟣 open but share-alike or copyleft · 🟠 usable, non-commercial only · ⚪ unclear or unverified, read the terms first · 🔴 no license file, so all rights reserved by default · ⚫ consult or read only
>
> Licenses were read from GitHub's search metadata, Hugging Face cards, or the source page. They were **not** audited file by file. Check again before you copy anything into an app.

---

## Start here: twelve finds that connect to what's already in this repo

Think of this section as the tasting menu: one bite from each part of the map, picked because it fits something you already have.

| For… | Look at | Why |
|---|---|---|
| `waite-analises/` | [Pictorial Key, structured](https://huggingface.co/datasets/npobognik/pictorial-key-to-the-tarot) 🟢 | Waite's 1910 card chapters already split into JSON: the picture description, upright and reversed meanings, and the extra minor-arcana meanings. Your source text, machine-ready. |
| `tarot-polis/` (many masters) | [StarTarot RWS + Golden Dawn](https://huggingface.co/datasets/StarTarotOnline/tarot-rws-historical-meanings) 🔵 and [Open 777](https://github.com/adamblvck/open_777) ⚪ | Two more "voices" to set beside your 15 masters: Waite's own words plus the Golden Dawn correspondences, and Crowley's *Liber 777* tables as data. |
| `taro-quebrado/`, `combinations/` | [ODI/BACODI, Calvino's *Crossed Destinies* as an ontology](https://umanisticadigitale.unibo.it/article/view/19013) 🔵 | Academics modelled Calvino's tarot novel as a knowledge graph in which each card is a narrative unit with its relations. It's the closest thing out there to a formal grammar of card combinations. |
| `taro-quebrado/` | [Dendory: 5,770 three-card readings](https://huggingface.co/datasets/Dendory/tarot) 🔵 | Synthetic (ChatGPT) readings for random triples. It's worth having as a baseline to compare against, not to imitate. |
| `gen/` | [Woodcut Tarot: the Noblet deck in SVG](https://github.com/SONDLecT/woodcut-tarot) 🟢 | All 78 Marseille cards traced as vectors from Jean Noblet (Paris, c. 1650). They're scalable, recolourable, and CC0. |
| `gen/skins/` | [Basteleur typeface](https://github.com/Ragoli/basteleur-css) 🔵 | A font drawn with the Marseille lettering in mind (OFL). |
| `img/` (Visconti-Sforza crops) | [Cary-Yale Visconti at the Beinecke](https://beinecke.library.yale.edu/node/64988) ⚪ · [Morgan MS M.630](https://www.themorgan.org/node/186226) ⚪ | The holding institutions. Yale says its deck is fully digitised (67 cards). |
| Deck history | [Historical Tarot Decks (Marselia)](https://huggingface.co/datasets/marselia/historical-tarot-decks) 🔵 | 58 decks, 3,839 cards and 2,109 scan records from c. 1440 to 2019, with image URLs. It works as a card catalogue for museum scans. |
| `lenormand-app/` | [deck-oracle](https://github.com/thabata-marchi/deck-oracle) 🔵 | A tarot and Lenormand reader in PT/EN/ES with webcam card recognition and per-deck retrieval over MCP. |
| Multilingual UI | [Fatesight 78 cards × 6 languages](https://huggingface.co/datasets/fatesight/tarot-78-cards-6-languages) 🔵 | Short meanings in parallel across EN, ES, IT, DE, FR and **PT-BR**. |
| Spanish deck | [Baraja española in SVG](https://github.com/gjenkins20/spanish-playing-cards-svg) 🟣 | High-quality vectors (CC BY-SA 3.0 per the description). |
| AI imagery | [flux-tarot-v1](https://huggingface.co/multimodalart/flux-tarot-v1) 🟠 | A LoRA trained on public-domain 1920 Rider-Waite scans; it draws "in RWS style". It sits on FLUX.1-dev, so non-commercial terms apply. |

---

## 1. Structured data: card meanings as tables

The "dictionaries" of the digital world. Most cover Rider-Waite-Smith; very few cover Marseille.

| Resource | What it is | License |
|---|---|---|
| [Pictorial Key, structured](https://huggingface.co/datasets/npobognik/pictorial-key-to-the-tarot) | Waite 1910, 78 cards as JSON | 🟢 CC0 |
| [StarTarot RWS historical meanings](https://huggingface.co/datasets/StarTarotOnline/tarot-rws-historical-meanings) | Waite + Golden Dawn correspondences, Zenodo DOI | 🔵 CC BY 4.0 |
| [tarot-json](https://github.com/metabismuth/tarot-json) | The classic small JSON + images, widely forked | 🔵 MIT |
| [Tarotoo dataset](https://github.com/Tarotoo-com/tarotoo-tarot-dataset) | JSON/JSONL/CSV, npm/PyPI packages, MCP server | 🔵 MIT |
| [Fatesight, 6 languages](https://huggingface.co/datasets/fatesight/tarot-78-cards-6-languages) | Parallel short meanings incl. PT-BR | 🔵 CC BY 4.0 |
| [Love-oracle dataset, 22 languages](https://github.com/Misko4b/love-oracle-tarot-dataset) | Love keywords, element, yes/no polarity | 🔵 CC BY 4.0 |
| [Tarovia meanings](https://github.com/secondwindlimited/tarovia-tarot-card-meanings) | EN + ZH | ⚪ custom |
| [tarot-card-data](https://github.com/smallcat419/tarot-card-data) | 78 cards, keywords | 🟢 CC0 (by description) |
| [tarot-spread-sdk](https://github.com/mamta-epili/tarot-spread-sdk) | TypeScript: data, 8 spreads, seeded daily draws | 🔵 MIT |
| [Historical Tarot Decks (Marselia)](https://huggingface.co/datasets/marselia/historical-tarot-decks) | 58 decks, 3,839 cards, scan records | 🔵 CC BY 4.0 |
| [Historical decks (foolmade)](https://huggingface.co/datasets/foolmade/historical-tarot-decks) | 35 decks: date, maker, where held, survival | 🔵 CC BY 4.0 |
| [lenormand-json](https://github.com/KevinGuo1007/lenormand-json) | Lenormand counterpart of tarot-json | 🔵 MIT |
| [lenormandRepo](https://github.com/StellaWQL/lenormandRepo) | Large Chinese-language Lenormand reference | 🔴 none |
| [Arcanum](https://github.com/Eli15x/Arcanum) | Brazilian, deck-agnostic data API | 🔴 none |

> **A warning label.** Many of the newest datasets (2026) are published by commercial reading sites: Tarotoo, StarTarot, Fatesight, Tarovia, Marselia, Foolmade, Deckaura. The licenses are real and generous, but the datasets also work as marketing. Read a sample before you trust the content.

## 2. Primary texts: the old books, free to read

| Resource | What it is | License |
|---|---|---|
| [Pictorial Key to the Tarot (Wikisource)](https://en.wikisource.org/wiki/The_Pictorial_Key_to_the_Tarot) | Waite 1910/11, proofread transcription | 🟢 PD in the US (see §11) |
| [sacred-texts.com: tarot](https://sacred-texts.com/tarot/index.htm) | PKT, Mathers' *The Tarot* (1888), RWS copyright FAQ | 🟢 mostly PD |
| [Gutenberg #43548](https://www.gutenberg.org/ebooks/43548) | de Laurence's 1918 copy of Waite's PKT, clean edition | 🟢 PD (US) |
| [Gutenberg #42008: *Telling Fortunes by Cards*](https://www.gutenberg.org/ebooks/42008) | Playing-card cartomancy methods | 🟢 PD (US) |
| [Gutenberg #19687: *The Square of Sevens*](https://www.gutenberg.org/ebooks/19687) | Card divination on a 7×7 grid of ordinary cards | 🟢 PD (US) |
| [*Manual of Cartomancy* (Grand Orient = Waite, 1909)](https://archive.org/download/soi-book-collection-3/manual-of-cartomancy-and-occult-divination.pdf) | Waite under a pseudonym: playing cards, tarot and more | 🟢 likely PD |
| [Court de Gébelin, *Monde primitif* vol. 8 (1781)](https://en.wikipedia.org/wiki/Antoine_Court_de_G%C3%A9belin) | The essay that launched occult tarot (the "Egyptian" myth) | 🟢 PD, scans via Google Books |
| *Arte de echar las cartas por medio de la baraja española* (Calleja, Madrid, 1876) | Classic Spanish-deck cartomancy; cited as held by the [Biblioteca Digital Hispánica](https://bdh.bne.es) | ⚪ record not located |
| [Old Spanish cartomancy text (core.ac.uk)](https://core.ac.uk/download/335291521.pdf) | Period spelling; date and rights not checked | ⚪ |

## 3. Images and museum collections

These are the actual cards: museum scans, open-access collections, and repos that bundle public-domain decks.

| Resource | What it is | License |
|---|---|---|
| [1920 Rider-Waite scans (HF)](https://huggingface.co/datasets/multimodalart/1920-raider-waite-tarot-public-domain) | 78 scans; a cleaned variant also exists | 🟢 source PD in the US |
| [TarotCards (mixvlad)](https://github.com/mixvlad/TarotCards) | RWS, Sola Busca, Marseille and more + resize tools | 🔵 MIT (code) |
| [tarot-decks-cc0](https://github.com/zipius1/tarot-decks-cc0) | Tarot, Marseille, Lenormand, oracle decks for apps | 🟢 claimed |
| [The Recursive Tarot](https://github.com/PlayfulProcess/recursive-tarot) | Genealogy of historical decks rendered from PD sources | 🔵 Apache-2.0 |
| [Cary-Yale Visconti (Beinecke)](https://beinecke.library.yale.edu/node/64988) | c. 1428–47, digitised | ⚪ per image |
| [Cary Playing Card Database](https://beinecke.library.yale.edu/node/64904) | Thousands of decks: Marseille, animal tarots, Este cards | ⚪ |
| [Ancien Tarot de Marseille (Yale)](https://collections.library.yale.edu/catalog/10991686) | 78-card Marseille, digitised | ⚪ |
| [Visconti-Sforza at the Morgan](https://www.themorgan.org/node/186226) | 35 cards + curator video | ⚪ |
| [Morgan online exhibition: Tarot](https://www.themorgan.org/exhibitions/online/tarot/12) | Curated show, also uses Brera's Sola Busca images | ⚪ |
| [BnF/Gallica Marseille deck (via Europeana)](https://www.europeana.eu/en/item/9200518/ark__12148_btv1b10537348r) | 77 stencil-coloured woodcuts, Paul Marteau collection | 🟠 BnF non-commercial |
| [BnF: Vachier tarot (1639)](https://www.bnf.fr/fr/un-tarot-qui-rebat-les-cartes-collections) | New acquisition, announced for Gallica | 🟠 |
| [Cooper Hewitt: Minchiate](https://collection.cooperhewitt.org/objects/18165947) | 17th-c. Florentine 97-card tarot | 🟢 CC0 |
| [The Met: tarot](https://www.metmuseum.org/perspectives/tarot) | Essay + objects under Met Open Access | 🟢 for PD objects |
| [Public Domain Review: Sola Busca](https://publicdomainreview.org/collection/sola-busca/) | Oldest complete 78-card deck (c. 1491) | 🟢 |
| [Rider-Waite on Wikipedia → Commons](https://en.wikipedia.org/wiki/Rider%E2%80%93Waite_Tarot) | Links to the Commons category of 1909 scans | 🟢 per Commons |
| [World of Playing Cards](https://www.wopc.co.uk/tarot/divination) | Vast illustrated reference: tarot, cartomancy, regional patterns | ⚫ |
| [OpenGameArt: major arcana](https://opengameart.org/content/tarot-cards-major-arcana) | Game-art set | ⚪ |

## 4. Vectors and typography

| Resource | What it is | License |
|---|---|---|
| [Woodcut Tarot](https://github.com/SONDLecT/woodcut-tarot) | Noblet Marseille, all 78 as SVG | 🟢 CC0 |
| [Spanish playing cards SVG](https://github.com/gjenkins20/spanish-playing-cards-svg) | Baraja española | 🟣 CC BY-SA 3.0 |
| [French tarot cards SVG](https://github.com/esHome33/tarot_french_cards) | Cards of the French tarot *game* | 🟢 CC0 |
| [SVG-cards](https://github.com/htdebeer/SVG-cards) | Standard 52-card deck, one SVG | 🟣 LGPL-2.1 |
| [Vector Playing Cards](https://sourceforge.net/projects/vector-cards/) | Hand-made poker-size deck | 🟣 LGPL-3.0 |
| [BackDeck](https://github.com/victorwestmann/BackDeck) | Tarot card backs as SVG | 🟣 AGPL-3.0 |
| [Basteleur](https://github.com/Ragoli/basteleur-css) | Marseille-inspired typeface | 🔵 OFL-1.1 |

## 5. AI and machine learning

Here the map splits three ways. **Image models** learn the *look* of tarot, **language models** learn its *talk*, and **vision datasets** teach a camera to *recognise* a card on the table.

**Image models (LoRAs):**

| Resource | Notes | License |
|---|---|---|
| [flux-tarot-v1](https://huggingface.co/multimodalart/flux-tarot-v1) | Trained on the 1920 RWS scans; 152k downloads | 🟠 FLUX.1-dev base |
| [flux-lora-vintage-tarot](https://huggingface.co/dooart/flux-lora-vintage-tarot) | Vintage style | 🟠 |
| [Ton618 Tarot Cards](https://huggingface.co/prithivMLmods/Ton618-Tarot-Cards-Flux-LoRA) | Another style | 🟠 |
| [tarot-ideogram-4](https://huggingface.co/multimodalart/tarot-ideogram-4) | Same style ported to Ideogram 4; also Z-Image and FLUX.3 versions | ⚪ |

**Language models and datasets:**

| Resource | Notes | License |
|---|---|---|
| [tinyllama-tarot-v1](https://huggingface.co/barissglc/tinyllama-tarot-v1) | Small reading model (PEFT adapter) | 🔵 Apache-2.0 |
| [ru-tarot](https://huggingface.co/coyotle/ru-tarot) | Llama-3 8B, RU/EN, GGUF for local use | 🔵 Llama 3 |
| [Dendory/tarot](https://huggingface.co/datasets/Dendory/tarot) | 5,770 synthetic three-card readings | 🔵 MIT |
| [Prophet Tarot Zodiac 50K](https://huggingface.co/datasets/WithinUsAI/The_Prophet_Tarot_Zodiac_50K) | 50k synthetic instructions; quality unknown | ⚪ |
| [HaawkeNeural/tarot](https://huggingface.co/datasets/HaawkeNeural/tarot) | Card images | 🔵 MIT |

**Card recognition (computer vision):**
[Roboflow, 78 classes](https://universe.roboflow.com/reconnaissance-tirage-de-tarot/tarot-cards-wxtw6-ulgwh) ⚪ · [TarotVision-DE, 79 classes](https://universe.roboflow.com/tarotvision/tarotvision-de-classification/model/8/train/results) ⚪ · and the [deck-oracle](https://github.com/thabata-marchi/deck-oracle) app, which already wires a webcam to a reader.

**Research on meaning and machines:**

| Resource | Notes |
|---|---|
| [*Interpretive Cultures* (CHI '26)](https://arxiv.org/abs/2602.11367) | How people make meaning when AI reads their cards; randomness as a source of "resonance". |
| [*Tarot-Based Narrative Generation* (Sullivan, Eladhari, Cook, 2018)](https://pcgworkshop.com/archive/sullivan2018tarotbased.pdf) | The cards generate movie-like story synopses and taglines. |
| [SemantikosLab](https://github.com/SemantikosLab/semantikoslab-tarot) 🔴 | Tarot as a symbolic language: NLP, knowledge graphs, embeddings (FR). |
| [ACP](https://github.com/templeoflum/ACP) 🔴 | Archetypes placed in an 8-dimensional space across mythology, psychology and divination. |
| [dril-tarot](https://github.com/signalnine/dril-tarot) 🔴 | Embedding match from any text to the nearest card: a template for "which card is this sentence?". |
| [shuangxi](https://github.com/leeannmperry/shuangxi) 🔴 | Invents new arcana by clustering word embeddings. |

## 6. Engines, libraries, APIs and agent tools

| Resource | What it is | License |
|---|---|---|
| [arcanite](https://github.com/katelouie/arcanite) | Python: deterministic meaning assembly via retrieval, then optional LLM synthesis | 🔵 MIT |
| [Tarot.js](https://github.com/MarketingPipeline/Tarot.js) | JS decks, custom spreads, draws | 🔵 MIT |
| [tarot-api (ekelen)](https://github.com/ekelen/tarot-api) | The most-starred RWS REST API | 🔴 none |
| [deck-oracle](https://github.com/thabata-marchi/deck-oracle) | Tarot + Lenormand, webcam, MCP, voice, PT/EN/ES | 🔵 MIT |
| [tarot-skill](https://github.com/daman-ovo-0404/tarot-skill) | Agent skill with a theory of card-to-card relations (ZH) | 🔵 MIT |
| [esoteric-tarot-3d](https://github.com/gloriaowowo/esoteric-tarot-3d) | Each card annotated from its image so the AI "looks" first | 🔵 MIT |
| [tarot-mcp](https://github.com/fzlzjerry/tarot-mcp) · [swift-tarot-mcp](https://github.com/junebash/swift-tarot-mcp) · [tarot-agent-skill](https://github.com/hermeticai/tarot-agent-skill) | MCP servers and skills for Claude-style agents | 🔵 MIT |
| [mingyu](https://github.com/Brhiza/mingyu) | 48 divination engines (bazi, ziwei, I Ching, astrology, tarot…) + MCP | 🔵 MIT |
| [taibu](https://github.com/hhszzzz/taibu) | Multi-system divination agent | ⚪ |
| [chatgpt-tarot-divination](https://github.com/dreamhunter2333/chatgpt-tarot-divination) | Most-starred tarot repo on GitHub (~1k ★) | 🔵 MIT |
| [arcana-os](https://github.com/priscilapower/arcana-os) | Monorepo of tarot packages | 🔵 Apache-2.0 |

> **The Chinese ecosystem is the biggest.** The top-starred projects are Chinese multi-system "metaphysics workstations" that treat tarot as one system among 48, with MCP servers and agent skills. That's a very different idea of tarot software: tarot as one module in a library of divination systems.

## 7. Reading devices: tarot outside the browser

| Resource | What it is | License |
|---|---|---|
| [fz-tarot](https://github.com/pionaiki/fz-tarot) | A spread on a Flipper Zero gadget | 🟣 GPL-3.0 |
| [tarot.koplugin](https://github.com/hluiz2628-blip/tarot.koplugin) | Draw, read and journal on an e-ink reader (KOReader) | 🔴 none |
| [Obsidian Tarot Practice](https://github.com/w8s/obsidian-tarot-practice) | Intention-seeded randomness; physical or digital draws | 🔵 MIT |
| [second-brain-tarot-plugin](https://github.com/neon-weaver/second-brain-tarot-plugin) | Reads the cards against your own notes | 🔵 MIT |
| [ascii-tarot](https://github.com/lawreka/ascii-tarot) | Terminal readings, full ASCII deck | 🔵 MIT |
| [Gesture tarot in 3D](https://github.com/rainbowyuyu/tarot) | No mouse, only hands: ritual as interaction design | 🔵 Apache-2.0 |
| [NFC tarot reader (Arduino forum)](https://forum.arduino.cc/t/nano-esp32-nfc-tarot-reader-storing-78-variable-length-records-offlinegeneral-guidance/1456796) | Physical cards with NFC tags read by an ESP32 | ⚪ |
| [Oblique Strategies](https://github.com/joelparkerhenderson/oblique-strategies) | Eno and Schmidt's prompt cards, a non-divinatory oracle | 🔴 texts copyrighted |

## 8. Tarot as a card game

Before it was an oracle, tarot was a trick-taking game, and it still is one in France, Austria and Italy.

[A History of Games Played with the Tarot Pack](https://tarotgame.org/) ⚫ (companion to Dummett & McLeod, rules for 200+ games) · [pagat.com](https://www.pagat.com) ⚫ (card-game rules, including Spanish-deck games) · [TarotClub](https://github.com/tarotclub) 🟣 GPL-2.0, C++ engine · [webtarot](https://github.com/mmai/webtarot) ⚪ Rust/WASM · [RL-tarot](https://github.com/sjoerdapp/RL-tarot) ⚪ reinforcement-learning player.

## 9. Spanish deck, playing-card cartomancy and baralho cigano

This is the thinnest part of the map. Most Spanish-deck material online is low-quality SEO pages, so the solid finds are few:

| Resource | What it is | License |
|---|---|---|
| [Spanish playing cards SVG](https://github.com/gjenkins20/spanish-playing-cards-svg) | The deck itself, vectorised | 🟣 |
| [WOPC: *Significado de los naipes*](https://wopc.co.uk/tarot/cartomancy-oracle-and-divination-cards/significado-de-los-naipes) | Historic Spanish fortune-telling deck with meanings printed on the cards | ⚫ |
| [Sforzameanings](https://github.com/gabilixsm-blip/Sforzameanings) | Spanish-deck, Marseille and RWS meanings side by side (ES) | 🔴 |
| Calleja 1876, *Arte de echar las cartas* | See §2: the key public-domain Spanish source, still to be located at the BDH | ⚪ |
| [Fournier Museum (Vitoria)](https://en.wikipedia.org/wiki/Fournier_Museum_of_Playing_Cards) | 24,000+ items centred on the Spanish deck; no online catalogue found | — |
| [olney-engine](https://github.com/sebastien88-stack/olney-engine) | Olney Richmond's 52-card "Mystic Test Book" system as code | 🟣 GPL-3.0 |
| Gutenberg [#42008](https://www.gutenberg.org/ebooks/42008), [#19687](https://www.gutenberg.org/ebooks/19687) | Playing-card methods in English | 🟢 |
| [Tarog](https://github.com/tartaponei/Tarog) | Brazilian tarot + baralho cigano player with numerology | 🔴 |
| [UFRJ thesis on baralho cigano](https://pantheon.ufrj.br/bitstream/11422/13854/1/LQuintilhano.pdf) | Brazilian academic work; I could not open it to confirm its content | ⚪ |

## 10. Devices for crossing meanings

This is the tangential shelf: systems that aren't tarot but share its grammar of *finite symbols × combination × interpretation*. They're useful as extra layers, as metaphors, or as engines for `combinations/`.

| Resource | Why it's interesting | License |
|---|---|---|
| [Open 777](https://github.com/adamblvck/open_777) | Crowley's correspondence tables as JSON/CSV: each card linked to planets, letters, colours, perfumes… a ready-made cross-reference matrix | ⚪ |
| [Toth Tarot Handbook](https://github.com/ctrlaltjakub/Toth-Tarot-Handbook) | Interactive Thoth encyclopedia with Tree of Life and astrology cross-links | 🔵 MIT |
| [I Ching, Wilhelm-Baynes dataset](https://github.com/adamblvck/iching-wilhelm-dataset) | 64 hexagrams as JSON/CSV (the 1950 translation itself is copyrighted) | ⚪ |
| [I Ching hexagrams JSON](https://github.com/shengyustudio/i-ching-hexagrams) · [iching-dataset](https://github.com/frankchen-sketch/iching-dataset) | Open alternatives: classical text, pinyin, line structure | 🔵 / 🟢 |
| [geomancy](https://github.com/theratbeing/geomancy) + [the 16 figures' qualities](https://www.princeton.edu/~ezb/geomancy/figures.html) | 16 binary figures that combine by rule: the most "algebraic" divination system, handy as a model for formal card pairing | 🟣 / ⚪ |
| [ODI/BACODI (Calvino)](https://umanisticadigitale.unibo.it/article/view/19013) + [browser](https://projects.dharc.unibo.it/odi/significati/diavolo) | Each card's meanings tracked across Calvino's stories: a literary combination dictionary | 🔵 |
| [Tarot & Yarn Spinner](https://yarnspinner.dev/blog/tarot-yarn-spinner/) | Game writers' view of tarot as a story engine | ⚪ |
| ACP, dril-tarot, shuangxi (§5) | Coordinates and embeddings: meaning as geometry | 🔴 |

## 11. Scholarship and community

- **Books (copyrighted, worth a library trip):** Michael Dummett, *The Game of Tarot* (1980); Decker, Depaulis & Dummett, *A Wicked Pack of Cards* (1996); Dummett & McLeod, *A History of Games Played with the Tarot Pack* (2004); Thierry Depaulis, *Le Tarot révélé* (2013).
- **Online:** [Tarot History Forum](https://www.forum.tarothistory.com) · [trionfi.com](http://trionfi.com) · [naibi.net (Franco Pratesi's archival papers)](http://www.naibi.net) · [Tarot Heritage: French occult tarot](https://tarot-heritage.com/history-4/french-occult-tarot/).
- **Semiotics:** Inna Semetsky, ["Reading signs: Semiotics and depth psychology"](https://www.degruyterbrill.com/document/doi/10.1515/semi.2009.060/pdf), *Semiotica* 176 (2009): Peirce, Jung and tarot.

## 12. Pitfalls found along the way

1. **Name collisions.** Most "TAROT" papers on Hugging Face are ML acronyms (authorship obfuscation, data selection, code generation), and `Laplace-AI-Research/tarot-draw-8b` is a *forecasting* model. None of them is about cards.
2. **Synthetic text.** Dendory and Prophet 50K were written by LLMs. Training on them teaches a model to sound like ChatGPT reading tarot.
3. **Rider-Waite copyright is split.** The 1909 deck and Waite's book are public domain in the US. In the EU and UK the term runs 70 years after the last author's death (Smith d. 1951, Waite d. 1942), so treat it as PD from 2022, and check if it matters.
4. **LoRAs inherit their base license.** The FLUX.1-dev tarot LoRAs carry FLUX.1-dev's non-commercial terms, whatever their own card says.
5. **"No license" ≠ free.** 11 entries here have no license file, which legally means "look, don't copy".

## 13. Not yet verified, and where to dig next

- **Gallica:** no confirmed digitised Conver (1760) or Noblet scans. Search the Gallica catalogue for *Conver* and *Noblet* directly.
- **Biblioteca Digital Hispánica:** the 1876 Calleja *Arte de echar las cartas* wasn't reachable from here.
- **Accademia Carrara:** no online image page found for its 26 Visconti-Sforza cards.
- **Olney Richmond's *Mystic Test Book* (1893):** no free text found; only the code port above.
- **Brazil:** no public-domain baralho cigano or playing-card cartomancy book found yet. BNDigital, Brasiliana and Internet Archive are the next places to search.
- A Kaggle mirror of tarot data (`lsind18`) is cited by other repos but wasn't confirmed.
