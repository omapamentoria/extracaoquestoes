# Mutirão puc_sp — tabela (4 questões)

O extrator montou uma tabela sozinho. Compare com o recorte: corrija célula por célula (statement_sub) ou confirme que está certa.

Formato da resposta (um objeto JSON; junte ao `ferramentas_nuvem/fabrica/correcoes/puc_sp.json`):
```json
{"<origem>": {"motivo": "o que foi lido no recorte", "statement_sub": [["regex que acha o trecho", "texto certo"]],
              "alt_sub": {"B": ["regex", "texto"]}, "alternativas": {"C": "texto inteiro"}, "remove_imagens": [2]},
 "_fora": {"<origem>": "motivo (só se for impossível ter certeza)"},
 "_casa": {"<origem>": [<id no banco>, "motivo"]}}
```
Regras: cópia fiel do recorte, nada inventado. Na dúvida, `_fora` com o motivo. Nunca mude o gabarito.

## P6997-Q071
- recorte: `_banco/pendentes/puc_sp/P6997-Q071.png`
- motivos: tabela transcrita automaticamente — conferir

```
Um trecho de uma das cadeias da molécula de DNA tem a seguinte sequência de bases nitrogenadas:

{{img:1}}

Abaixo, temos os códons correspondentes a quatro aminoácidos:

| <u>Aminoácido</u> | <u>Códons</u> |
|---|---|
| Cisteína | UGU , UGC |
| Fenilalanina | UUU , UUC |
| Glicina | GGU, GGC, CGA, GGG |
| Isoleucina | AUU, AUC |

Suponha que, em um caso de mutação, a terceira base daquele trecho de DNA, que se encontra sublinhada (A), seja substituída pela base Guanina.

Essa nova situação
  (A) acarretaria modificação em parte da sequência de aminoácidos da proteína a ser sintetizada.
  (B) acarretaria modificação em todos os códons subsequentes no trecho do RNA mensageiro correspondente.
  (C) não acarretaria modificação na sequência de nucleotídeos do RNA mensageiro correspondente.
  (D) não acarretaria modificação na sequência de aminoácidos da proteína a ser sintetizada.
```

## P7005-Q021
- recorte: `_banco/pendentes/puc_sp/P7005-Q021.png`
- motivos: tabela transcrita automaticamente — conferir

```
**• Questão 21•**

**Dados os valores de energia de ligação em kJ/mol e a reação a seguir, calcule o** ∆**H desse processo.**

H<sub>2(g)</sub> + Cl<sub>2(g)</sub> → 2 HCl<sub>(g)</sub>

| **Ligação** | **Energia (kJ/mol)** |
|---|---|
| **H-H** | **436** |
| **Cl-Cl** | **242** |
| **H-Cl** | **431** |
  (A) – 184 kJ/mol.
  (B) + 184 kJ/mol.
  (C) + 247 kJ/mol.
  (D) – 247 kJ/mol.
```

## P7005-Q024
- recorte: `_banco/pendentes/puc_sp/P7005-Q024.png`
- motivos: tabela transcrita automaticamente — conferir; sem gabarito (resposta esperada); alternativas fora do padrão A–E; sem gabarito; o extrator não leu a letra desta questão (o oficial tem)

```
**• Questão 24•**

Considere as constantes de ionização dos ácidos fosfórico e fosforoso em solução aquosa a 25ºC e analise as afirmações a seguir.

I – Considerando a fórmula estrutural do ácido fosforoso, apenas  
2 átomos de hidrogênio estão ligados a átomos de oxigênio.  
II – O ácido fosforoso possui a fórmula H<sub>3</sub>PO<sub>3</sub> e, portanto, possui  
3 hidrogênios ionizáveis.

| **Ácido** | **Ka** |
|---|---|
| **Ácido fosfórico** | K = 7,5 x 10-3 1 K = 6,2 x 10-8 2 K = 3,6 x 10-13 3 |
| **Ácido fosforoso** | K = 1,6 x 10-2 1 K = 7,0 x 10-7 2 |

III – O ácido fosfórico possui a fórmula H<sub>3</sub>PO<sub>2</sub> e pode ser classificado como oxiácido e triácido.

**Assinale a(s) afirmativa(s) CORRETA(S).**

```

## P7011-Q036
- recorte: `_banco/pendentes/puc_sp/P7011-Q036.png`
- motivos: tabela transcrita automaticamente — conferir

```
composta por duas cadeias polipeptídicas de alfa-globina e duas de beta-globina. Existem mutações que alteram a composição de aminoácidos da beta-globina, originando as formas variantes HbS, HbC e HbG. O quadro a seguir mostra os sete primeiros aminoácidos que compõem a beta-globina da HbA e as variações encontradas na composição de HbS, HbC e HbG.

{{img:1}}

A seguir, são fornecidas as sequências de bases Considere,também,aseguinteequivalênciaentrecódons nitrogenadasdequatrofitas-moldedeDNAresponsáveis eaminoácidosdocódigogenético:  
por codificar para esses sete primeiros aminoácidos da  
beta-globina. A primeira sequência (DNA 1) corresponde  
àquela responsável por determinar o trecho inicial da  
beta-globinaencontradanaHbA.

DNA1: CAC GTG GAC TGA GGA CTC CTC

DNA2: CAC GTG GAC TGA GGA CTC CCC

DNA3: CAC GTG GAC TGA GGA TTC CTC

DNA4: CAC GTG GAC TGA GGA CAC CTC

| Códons (RNA-m) | Aminoácidos |
|---|---|
| GGU, GGC, GGA, GGG | Glicina |
| AAA, AAG | Lisina |
| GUU, GUC, GUA, GUG | Valina |
| GAA, GAG | Ácido Glutâmico |

**Pode-se afirmar que as hemoglobinas produzidas a partir dos DNA 2, 3 e 4 são, respectivamente,**
  (A) HbG,HbCeHbS.
  (B) HbC,HbGeHbS.
  (C) HbS,HbCeHbG.
  (D) HbG,HbSe HbC.

{{img:2}}
```
