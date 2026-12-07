# tarô

Um hub de projetos, experimentos e ideias relacionados a tarô. Cada pasta é independente — não há necessariamente coesão entre elas, e cada coisa existe por si só.

---

## Projetos

### [`taro-quebrado/`](./taro-quebrado/)
Leitor de combinações de cartas de tarô. Aplicação web standalone que usa um dicionário local (`cartas.json`) com descrições e dinâmicas das cartas.

### [`tarot-polis/`](./tarot-polis/)
Dicionário de interpretações do Tarô com 15 mestres diferentes. App React/Vite compilado.

### [`lenormand-app/`](./lenormand-app/)
Lenormand Pairs: leitor de combinações do baralho Lenormand para celular — uma página, telas verticais, tudo ao alcance do polegar. Usa só o conteúdo de [`lenormand/`](./lenormand/): combinações, palavras-chave, significados e comparações de cada carta.

### [`waite-analises/`](./waite-analises/)
Consulta rápida das 21 cartas analisadas a partir de Waite: texto-fonte, núcleo consolidado e análise de cada uma, com busca e filtros por naipe e por padrão. Uma página, abre direto no navegador.

### [`gen/`](./gen/)
Experimento paralelo de visualização dos Arcanos Maiores.
Em [`gen/layouts/`](./gen/layouts/) há seis protótipos de layout do gerador para uso no
celular (retrato, uma mão) — mesmo motor, interfaces diferentes.
Em [`gen/skins/`](./gen/skins/) há seis peles visuais da tela atual — mesma estrutura, só o estilo muda.

### [`recursos/`](./recursos/)
Mapa exploratório do que existe por aí ligado a tarô: dados, textos antigos, imagens de museus, modelos de IA, bibliotecas, dispositivos de leitura, baralho espanhol e sistemas vizinhos para cruzar sentidos. Cada item traz a licença sinalizada; o índice legível por máquina está em `catalogo.json`.

### [`combinations/`](./combinations/)
Notas e documentação sobre dinâmicas e combinações de cartas — especialmente o Mago e A Torre.

---

## Estrutura geral

```
tarô/
├── taro-quebrado/     leitor de combinações (app web)
├── tarot-polis/       dicionário interpretativo com múltiplos mestres (app React)
├── lenormand-app/     combinações e cartas do Lenormand (app web, celular)
├── waite-analises/    21 cartas analisadas: fonte, núcleo e análise (página única)
├── gen/               visualizador de arcanos (experimento)
├── recursos/          catálogo de materiais externos (repos, dados, modelos, textos)
├── combinations/      notas sobre dinâmicas e combinações
├── new/               rascunhos e trabalho em andamento
└── upload/            arquivos brutos e drafts
```

---

Cada projeto/experimento aqui tem seu próprio contexto e pode estar em estágios diferentes de desenvolvimento ou ser simplesmente um arquivo que ficou.
