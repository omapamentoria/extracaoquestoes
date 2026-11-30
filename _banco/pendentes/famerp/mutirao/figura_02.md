# Mutirão famerp — figura (10 questões)

A figura pode estar cortada, ter texto dentro ou rótulo solto. Confira com o recorte; se o texto da figura já está no enunciado, nada a fazer.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/famerp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P7837-Q057
- recorte: `_banco/pendentes/famerp/P7837-Q057.png`
- motivos: imagem 1 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Analise os dados extraídos dos rótulos de duas marcas de água mineral.

{{img:1}}

A concentração de íons H<sup>+</sup> na água mineral 1 é da ordem de 10<sup>4</sup> vezes

que na água mineral 2. Contribuem para o elevado pH da água mineral 2 a presença dos íons

e  
.

As lacunas do texto são preenchidas, respectivamente, por
  (A) maior; sódio e potássio.
  (B) menor; bicarbonato e sódio.
  (C) menor; potássio e nitrato.
  (D) maior; bicarbonato e carbonato.
  (E) maior; bicarbonato e sódio.
```

## P7842-Q027
- recorte: `_banco/pendentes/famerp/P7842-Q027.png`
- motivos: texto curto solto junto da imagem (“(https://basearch.coc.fiocruz.br)”): pode ser rótulo da figura — conferir

```
Analise a charge, que representa Oswaldo Cruz e foi publicada no Rio de Janeiro em 1904.

{{img:1}}

(https://basearch.coc.fiocruz.br)

A charge
  (A) atesta a constitucionalidade da vacinação obrigatória para impedir a disseminação da varíola.
  (B) questiona o emprego da força para garantir o cumprimento da lei da vacinação obrigatória.
  (C) defende a urgência de vacinar a população para erradicar a epidemia de febre amarela.
  (D) ironiza a necessidade de recorrer ao exército para impedir a realização do processo de vacinação.
  (E) valoriza o empenho dos vacinadores para obter a adesão da população à medida saneadora.
```

## P7842-Q036
- recorte: `_banco/pendentes/famerp/P7842-Q036.png`
- motivos: texto curto solto junto da imagem (“(https://portal.iphan.gov.br)”): pode ser rótulo da figura — conferir

```
Observe a imagem da Pedra Furada, um dos pontos turísticos de contemplação do Parque Nacional da Serra da Capivara, localizado na região sudeste do Piauí.

{{img:1}}

(https://portal.iphan.gov.br)

Com base na imagem e em conhecimentos sobre Geomorfologia, afirma-se que a formação geológica da Pedra Furada está relacionada à
  (A) rocha granítica magmática modelada pela ação da água.
  (B) rocha de mármore metamórfico modelada pela ação da pressão e da temperatura.
  (C) rocha argilosa magmática modelada pela ação da chuva.
  (D) rocha basáltica ígnea modelada pela ação vulcânica.
  (E) rocha arenítica sedimentar modelada pela ação eólica.
```

## P7842-Q043
- recorte: `_banco/pendentes/famerp/P7842-Q043.png`
- motivos: texto curto solto junto da imagem (“(https://chc.org.br)”): pode ser rótulo da figura — conferir

```
A área hachurada do mapa destaca um importante bioma brasileiro.

{{img:1}}

(https://chc.org.br)

Uma das adaptações de certas espécies de plantas típicas desse bioma brasileiro é a presença de
  (A) folhas largas e perenes, que garantem alta taxa fotossintética.
  (B) caules com cascas delgadas, que as protegem das queimadas.
  (C) caules de grande porte, que facilitam a dispersão de sementes.
  (D) raízes aéreas, que facilitam a absorção de água do lençol subterrâneo.
  (E) espinhos numerosos, que reduzem a perda de água.
```

## P7842-Q056
- recorte: `_banco/pendentes/famerp/P7842-Q056.png`
- motivos: imagem 2 tem texto dentro (fórmula, esquema ou tabela) — conferir se não deveria ser texto

```
Em uma aula de química, 5 grupos de alunos realizaram um experimento que consistiu em reagir 1 g de ferro com 150 mL de solução de ácido clorídrico (HCl). Para o experimento foi empregado aço, que é uma liga do ferro. Essa reação ocorre de acordo com a equação química:

Fe (*s*) + 2HCl (*aq*)  
FeCl<sub>2</sub> (*aq*) + H<sub>2</sub> (*g*)

Os materiais disponibilizados para essa reação estão representados no quadro.

{{img:1}}

Na tabela são apresentadas as condições dos experimentos realizados pelos 5 grupos de alunos.

{{img:2}}

O grupo cujo experimento se processou com maior rapidez é o de número
  (A) 1.
  (B) 3.
  (C) 5.
  (D) 2.
  (E) 4.
```

## P7846-Q016
- recorte: `_banco/pendentes/famerp/P7846-Q016.png`
- motivos: texto curto solto junto da imagem (“(https://azquotes.com)”): pode ser rótulo da figura — conferir

```
Read the quote from basketball player Michael Jordan.

{{img:1}}

(https://azquotes.com)

According to the quote, Michael Jordan
  (A) thought that success or failure did not really matter to him at all.
  (B) preferred to follow others instead of creating his own path.
  (C) believed that avoiding challenges would bring him real success in life.
  (D) was completely satisfied with staying at an ordinary level of achievements.
  (E) wanted from the beginning of his life to go beyond mediocrity.
```

## P7846-Q020
- recorte: `_banco/pendentes/famerp/P7846-Q020.png`
- motivos: texto curto solto junto da imagem (“(https://westsidenewsny.com)”): pode ser rótulo da figura — conferir

```
Read the poster of a campaign launched by the New York State Office of Addiction Services and Supports (OASAS).

{{img:1}}

(https://westsidenewsny.com)

The campaign intends to
  (A) warn about the legal consequences of substance abuse.
  (B) engage the attention of individuals affected by addiction.
  (C) offer free transportation to addiction treatment centers.
  (D) advocate for a new addiction treatment method.
  (E) collect statistical data about drug use in New York State.
```

## P7846-Q027
- recorte: `_banco/pendentes/famerp/P7846-Q027.png`
- motivos: texto curto solto junto da imagem (“(https://digital.bbm.usp.br)”): pode ser rótulo da figura — conferir

```
Analise a imagem da litografia de Jean-Baptiste Debret, realizada em 1835 e intitulada “Mercado da Rua do Valongo”.

{{img:1}}

(https://digital.bbm.usp.br)

A imagem revela
  (A) o caráter doméstico das instalações, notável na decoração do ambiente e no mobiliário utilizado pelos escravizados e pelo traficante.
  (B) a impunidade desfrutada pelos comerciantes de africanos escravizados, mesmo após a abolição da escravidão no Brasil.
  (C) o contraste dos escravizados em relação ao traficante e ao senhor, expresso no vestuário e nos corpos dos personagens representados.
  (D) o início do movimento abolicionista no Brasil, evidenciando a união e a oposição dos escravizados à dominação senhorial.
  (E) a naturalidade da cena, manifestada na atitude displicente dos escravizados, do traficante e do senhor envolvidos na negociação.
```

## P7846-Q064
- recorte: `_banco/pendentes/famerp/P7846-Q064.png`
- motivos: texto curto solto junto da imagem (“(www.correiodopovo.com.br)”): pode ser rótulo da figura — conferir

```
Em determinada modalidade de disputas de tiro esportivo, os competidores utilizam pistolas de ar comprimido que disparam projéteis de 0,50 g com velocidade inicial de 180 m/s.

{{img:1}}

(www.correiodopovo.com.br)

A intensidade do impulso recebido pelo projétil, em um desses disparos, é de
  (A) 0,09 N · s.
  (B) 8,10 N · s.
  (C) 4,50 N · s.
  (D) 0,81 N · s.
  (E) 0,05 N · s.
```

## P7846-Q079
- recorte: `_banco/pendentes/famerp/P7846-Q079.png`
- motivos: texto curto solto junto da imagem (“*fora de escala*”): pode ser rótulo da figura — conferir

```
Um paralelepípedo retorretângulo tem base quadrada de lado medindo 4 cm, conforme mostra a figura.

{{img:1}}

*fora de escala*

Se a área total desse paralelepípedo é 112 cm<sup>2</sup>, seu volume é
  (A) 74 cm<sup>3</sup>.
  (B) 72 cm<sup>3</sup>.
  (C) 80 cm<sup>3</sup>.
  (D) 76 cm<sup>3</sup>.
  (E) 78 cm<sup>3</sup>.
```
