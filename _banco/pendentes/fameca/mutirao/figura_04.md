# Mutirão fameca — figura (8 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/fameca.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6431-Q009
- recorte: `_banco/pendentes/fameca/P6431-Q009.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
{{img:1}}

Um ponto E está sobre o lado AD do quadrilátero ABCD de maneira que AE = 2ED. Os ângulos
  (A) 15 cm<sup>2</sup>.
  (B) 12 cm<sup>2</sup>.
  (C) 9 cm<sup>2</sup>.
  (D) 18 cm<sup>2</sup>.
  (E) 21 cm<sup>2</sup>.
```

## P6431-Q019
- recorte: `_banco/pendentes/fameca/P6431-Q019.png`
- motivos: texto curto solto junto da imagem (“(www.gazetadopovo.com.br)”): pode ser rótulo da figura — conferir

```
A imagem 1 mostra uma área desmatada em processo inicial de recuperação natural. A imagem 2 mostra a mesma área após alterações significativas ao longo do processo de sucessão ecológica secundária.

{{img:1}}

(www.gazetadopovo.com.br)

O gráfico que expressa a real variação da produtividade primária líquida (I), da biodiversidade (II) e do número de espécies de gramíneas (III) ao longo do processo de sucessão ecológica secundária nessa área é
  (A) {{img:2}}
  (B) {{img:3}}
  (C) {{img:4}}
  (D) {{img:5}}
  (E) **7**

{{img:6}}
```

## P6431-Q032
- recorte: `_banco/pendentes/fameca/P6431-Q032.png`
- motivos: texto curto solto junto da imagem (“(www.ibge.com.br)”): pode ser rótulo da figura — conferir

```
Analise o mapa que mostra a população mundial total, segundo os países, em mil habitantes, em 2017.

{{img:1}}

(www.ibge.com.br)

A anamorfose é uma técnica que
  (A) conserva o fenômeno geográfico que está sendo cartografado, sem modificar as representações das áreas e dos territórios.
  (B) mantém a forma geográfica dos territórios enquanto ajusta a escala para representar dados econômicos ou populacionais, sem alterar a forma real das áreas.
  (C) mantém as proporções e a escala das áreas geográficas representadas, alterando os elementos de semiologia gráfica do mapa.
  (D) representa visualmente um fenômeno geográfico específico por meio da distorção das áreas e dos territórios, de acordo com a variação quantitativa.
  (E) reduz as distorções nas representações de grandes áreas, como continentes, eliminando as deformações provocadas pela projeção cartográfica.
```

## P6431-Q049
- recorte: `_banco/pendentes/fameca/P6431-Q049.png`
- motivos: texto curto solto junto da imagem (“(https://presse.louvre.fr)”): pode ser rótulo da figura — conferir

```
Analise a tela *A liberdade guiando o povo*, do francês Eugène Delacroix, pintada em 1831.

{{img:1}}

(https://presse.louvre.fr)

Recriada na cerimônia de abertura dos Jogos Olímpicos de Paris 2024, essa tela associa-se às mudanças vividas pela França a partir do final do século XVIII e simboliza prioritariamente a relação entre
  (A) proletariado e socialismo.
  (B) burguesia e barbárie.
  (C) violência e razão.
  (D) aristocracia e tirania.
  (E) transformação e renovação.
```

## P6435-Q007
- recorte: `_banco/pendentes/fameca/P6435-Q007.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
No plano cartesiano, os gráficos das funções f(x) = 8x – 15 e g(x) = kx<sup>2</sup> – 4x + 3, sendo k uma constante real, têm em comum apenas o ponto de coordenadas (p, q) do primeiro quadrante.

{{img:1}}

*fora de escala*

O valor de q é
  (A) 1.
  (B) 3.
  (C) 5.
  (D) 7.
  (E) 9.
```

## P6435-Q019
- recorte: `_banco/pendentes/fameca/P6435-Q019.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto; PENDENTE: o texto deste trecho precisa ser transcrito lendo a imagem da página; 0 alternativas encontradas (esperado 5); alternativas fora do padrão A–E

```
Leia a tirinha do cartunista Alexandre Beck.

{{img:1}}

(C) nas moscas.

(D) nas planárias.

(E) nas minhocas.

```

## P6435-Q020
- recorte: `_banco/pendentes/fameca/P6435-Q020.png`
- motivos: texto curto solto junto da imagem (“(www.eng.cam.ac.uk)”): pode ser rótulo da figura — conferir

```
A imagem ilustra a folha de uma planta eudicotiledônea.

{{img:1}}

(www.eng.cam.ac.uk)

As nervuras observadas nessa folha são constituídas por tecidos cuja função é
  (A) transportar seivas para várias células da planta.
  (B) transportar o gás O<sub>2</sub> para as células foliares.
  (C) captar a luz para a realização da fotossíntese.
  (D) aumentar a superfície de absorção de gás CO<sub>2</sub>.
  (E) realizar as trocas gasosas diretamente com o ar.
```

## P6435-Q053
- recorte: `_banco/pendentes/fameca/P6435-Q053.png`
- motivos: texto curto solto junto da imagem (“(www.ensinarhistoria.com.br)”): pode ser rótulo da figura — conferir

```
Analise a charge publicada pelo cartunista Belmonte em 1939.

{{img:1}}

(www.ensinarhistoria.com.br)

A charge ironiza o Pacto Germano-Soviético ao expor
  (A) a insuficiência da atuação da Liga das Nações, que fracassou ao impedir a articulação político-militar entre Alemanha e União Soviética.
  (B) a intenção dos governantes da Alemanha e da União Soviética de expandir a política antissemita para toda a Europa.
  (C) a carência de recursos bélicos dos dois países, que lutavam contra as tropas estadunidenses na Segunda Guerra Mundial.
  (D) a ambiguidade da aliança entre Alemanha e União Soviética, que interessava apenas circunstancialmente aos dois governantes.
  (E) a aliança entre Estados totalitários contra o ideal democrático representado pelos países do Ocidente europeu.
```
