# Waite · 21 cartas analisadas

Página única para consultar rápido as 21 cartas da compilação de análises
sobre *The Pictorial Key to the Tarot* (Waite, 1911): o texto-fonte, o
núcleo consolidado e o percurso analítico de cada uma.

Projeto paralelo: não depende de nenhuma outra pasta do repositório além
das miniaturas em [`../img/thumbs/`](../img/thumbs/), que já vão embutidas
no `index.html` gerado.

## Usando

- **Lista ou grade:** a lista mostra o núcleo de cada carta; a grade, só as
  imagens. A escolha fica salva no navegador.
- **Filtros:** naipe (Paus, Copas, Espadas, Ouros) e os padrões do
  quadro-síntese (mecanismo explícito, sem núcleo único, leitura popular
  refutada etc.).
- **Busca:** procura em todos os textos (análise, Waite e Bunning), sem
  ligar para acentos. Ao abrir uma carta, os termos ficam destacados e cada
  aba mostra quantas ocorrências tem. Enter abre o primeiro resultado.
- **Carta:** núcleo no topo; abas *Análise*, *Waite* (e *Bunning* no Sete de
  Copas). Toque na imagem para ampliar.
- **Navegar:** barra inferior com anterior e próxima, deslizar para os lados
  no celular, ou ← → no teclado. Nomes de cartas citados em itálico nos
  textos viram links.
- **Método** e **Síntese:** a nota metodológica e o quadro de padrões, com
  links para as cartas.
- Cada tela tem endereço próprio (`#/c/king-of-swords`,
  `#/c/seven-of-cups/bunning`, `#/sintese`), então dá para salvar atalhos.

## Abrindo

Abra `index.html` direto no navegador: não precisa de servidor. Funciona
offline; só as fontes vêm do Google Fonts e, sem rede, caem nas do sistema.

## Atualizando o conteúdo

O texto vem de `fonte.md`. Depois de editá-lo:

```
python3 build.py
```

Requer `markdown-it-py` e `Pillow` (`pip install markdown-it-py Pillow`).
O núcleo, o estágio do método e a confiança mostrados no topo de cada carta
ficam no dicionário `META` de `build.py`; os padrões do filtro, em
`PATTERNS`. Se uma carta for acrescentada à fonte, ela precisa entrar
também em `META`, senão o build para com erro.

## Arquivos

| Arquivo | O que é |
| --- | --- |
| `index.html` | A página pronta (gerada, não editar à mão) |
| `fonte.md` | Compilação das 21 cartas: texto-fonte e análise |
| `template.html` | Estilos e código da página |
| `build.py` | Junta fonte, template e miniaturas em `index.html` |
