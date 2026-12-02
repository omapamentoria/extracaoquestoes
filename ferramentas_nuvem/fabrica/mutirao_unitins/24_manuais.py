#!/usr/bin/env python3
# UNITINS (lote unitins_a): conferencias e transcricoes feitas a mao olhando o recorte da pagina. Roda depois de 23_reescreve.py.
import sys,os,json
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
import mutirao_util as U
L="unitins_a"; ALL="(?s)\\A.*\\Z"
def cfg(o,**k):
    c=U._carrega(L); e=c.get(o,{}); m=k.pop("motivo",None)
    if m: e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+m
    e.update(k); c[o]=e; U._grava(L,c)
# --- P9659 Q20: itens "( )" e alternativa D sem ")" no PDF; a frase "Após a leitura do texto..." e da Q19
cfg("P9659-Q020",statement_sub=[[ALL,"Analise as afirmativas a seguir sobre transformações de ordem política e econômica no cenário do mundo após a Segunda Guerra Mundial (1939-1945) e considere verdadeiras (V) ou falsas (F).\n\n( ) Redução da influência política, econômica e cultural da Europa.\n\n( ) Início de confronto político ideológico entre Estados Unidos (capitalista) e União Soviética (socialista), conhecido como Guerra Fria.\n\n( ) Ressurgimento da ideologia nazista na Alemanha.\n\n( ) Fortalecimento da posição imperialista e econômica dos Estados Unidos.\n\n( ) Incorporação da Polônia e Tchecoslováquia à URSS; a Áustria se tornou um país independente.\n\nA opção que apresenta a sequência correta, marcada de cime para baixo é:"]],
    alternativas_lista=[["A","F, V, V, V e F."],["B","V, F, V, V e F."],["C","F, F, V, V e V."],["D","V, F, V, F e V."],["E","V, V, F, V e V."]],apos_alternativas="",fontes=[],remove_imagens=[1,2],
    motivo="refeita lendo o recorte: a frase 'Após a leitura do texto...' do começo do recorte é da questão 19; itens ( ) em parágrafos; no PDF a alternativa D vem sem o ')' (D V, F, V, F e V) e 'cime' é como está impresso")
# --- P9663 Q13: matrizes eram imagens soltas no topo
cfg("P9663-Q013",statement_sub=[["\\A\\{\\{img:1\\}\\}\\n\\n\\{\\{img:2\\}\\}\\n\\n",""],["E a matriz\\n\\n,uma mensagem \\(B\\) foi criptografada na forma da matriz que C =A x B\\.","E a matriz \\(A = \\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}\\), uma mensagem (B) foi criptografada na forma da matriz \\(C = \\begin{pmatrix} 38 & 45 & 45 & 18 \\\\ 78 & 105 & 91 & 52 \\end{pmatrix}\\) de forma que C = A x B."]],
    remove_imagens=[1,2,3],motivo="matrizes A e C transcritas do recorte (estavam como imagens soltas no topo); tabela do código conferida (A=1 ... Z=26)")
# --- P9663 Q26: equacao quimica desenhada
cfg("P9663-Q026",statement_sub=[["\\{\\{img:1\\}\\}\\n\\nΔH > 0","\\(\\mathrm{X_2(g) + Z_3(g) \\rightleftharpoons X_2Z_3(g)}\\qquad \\Delta H > 0\\)"]],remove_imagens=[1,2],
    motivo="equação do equilíbrio (imagem) transcrita do recorte: X2(g) + Z3(g) ⇌ X2Z3(g), ΔH > 0; faixa da questão seguinte tirada")
U.subs(L,"P9663-Q023",[("Arol-do","Aroldo")],"hífen de quebra de linha: Arol-do → Aroldo (nome do geógrafo)")
# --- P9667
U.subs(L,"P9667-Q012",[("N<sub>3O</sub>","N<sub>3</sub>O"),("O<sub>4</sub>e C<sub>9</sub>","O<sub>4</sub> e C<sub>9</sub>")],"fórmulas conferidas no recorte: C17H23N3O, C4H4O4 e C9H19NO4 (o extrator tinha juntado o índice 3 ao O e colado o 'e')")
c=U._carrega(L); c["P9667-Q012"]["remove_imagens"]=[1]; U._grava(L,c)
cfg("P9667-Q038",motivo="conferido no recorte: palavras em destaque (negrito/sublinhado) todas no texto; nada faltando")
cfg("P9667-Q001",statement_sub=[["\\A\\{\\{img:1\\}\\}\\n\\n\\{\\{img:2\\}\\}\\n\\n\\{\\{img:3\\}\\}\\n\\n",""],["\\Z","\n\n{{imgx:1}}"]],remove_imagens=[1,2,3,4],
    imagens_extra=["/home/user/extracaoquestoes/_banco/questoes/UNITINS/2023/P9667/img/X_Q001_1.png"],
    motivo="figura do GPS (quadriculado A–T x 1–10 com alpha, beta e gamma) recortada inteira da página; as imagens soltas do topo eram pedaços cortados")
