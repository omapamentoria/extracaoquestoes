#!/usr/bin/env python3
# UNITINS (lote unitins_a): ultimas conferencias e as questoes que ficam FORA. Roda por ultimo.
import sys,os,json
sys.path[:0]=['/home/user/extracaoquestoes/ferramentas_nuvem/fabrica']
os.environ.setdefault("CORR_FILE","/home/user/extracaoquestoes/ferramentas_nuvem/fabrica/correcoes/unitins_a.json")
import mutirao_util as U
L="unitins_a"
def cfg(o,**k):
    c=U._carrega(L); e=c.get(o,{}); m=k.pop("motivo",None)
    if m: e["motivo"]=(e.get("motivo","")+"; " if e.get("motivo") else "")+m
    e.update(k); c[o]=e; U._grava(L,c)
# figuras (recortes completos) e conferencias
cfg("P9667-Q014",statement_sub=[["\\{\\{img:2\\}\\}\\n\\nEndorfina","{{imgx:1}}"]],remove_imagens=[1,2,3],imagens_extra=["/home/user/extracaoquestoes/_banco/questoes/UNITINS/2023/P9667/img/X_Q014_1.png"],
    motivo="figura das quatro moléculas (dopamina, serotonina, acetilcolina, endorfina, com os nomes) recortada inteira da página; a imagem do extrator cortava as bordas")
U.subs(L,"P9667-Q007",[("é necessário\n\nque\n\n{{img:3}}","é necessário que {{img:3}}")],"palavra 'que' solta antes da fórmula r = (2r)^(1/2) (imagem) voltou para a frase")
for o,m in (("P9667-Q002","conferido no recorte: o esquema dos trechos A–F (d e t de cada trecho) está inteiro na imagem"),
            ("P9667-Q003","conferido no recorte: a figura da plataforma (100 kg, 80 kg, 2,5 m, 5,0 m) está inteira na imagem"),
            ("P9667-Q015","conferido no recorte: octano, etanol e água estão nas imagens; faixas de Biologia e de questão tiradas"),
            ("P9667-Q019","faixa 'QUESTÃO' tirada; texto conferido"),("P9667-Q040","conferido no recorte: imagens 1 e 2 (Michelângelo e mão robótica) completas"),
            ("P9661-Q028","conferido no recorte: tabela (amostras A, B, C; massas 0,92/0,46/0,46; 0,72/0,36/0,36; 0,80/0,32/0,48) igual ao PDF"),
            ("P9665-Q011","conferido no recorte: quadro kg/m3 x MPa (330/22,6; 420/27,1) igual ao PDF"),
            ("P9665-Q013","conferido no recorte: tabela de vacinação (TO 304.309; 194.264; 12,22; 110.045; 6,92; 0; 64,21) igual ao PDF"),
            ("P9665-Q015","conferido no recorte: tabela de fatores (45/51; 30/33; 10/12; 15/??) igual ao PDF"),
            ("P9661-Q015","conferido no recorte: tabelas 1 e 2 estão na imagem; texto depois da E era da questão 16"),
            ("P9661-Q030","conferido: a imagem depois da alternativa E é a página da Tabela Periódica (anexo), não é figura desta questão"),
            ("P9661-Q050-ESP","conferido: figura depois da E é faixa/título do próximo bloco"),("P9663-Q050-ESP","conferido: figura depois da E é faixa do próximo bloco; imagem da propaganda já está na questão"),
            ("P9665-Q010","conferido no recorte: esquema de Mendel (Genes parentais, F1, F2, fenótipos) está na imagem; figura depois da E é faixa"),
            ("P9665-Q045","conferido: figura depois da E é faixa de disciplina")):
    cfg(o,motivo=m)
cfg("P9667-Q050-ING",apos_alternativas="",motivo="o rótulo 'Espanhol' depois das alternativas é título da próxima seção; tirado")
# FORA: bloco de idiomas (46-50) em que o texto-base e as alternativas de Inglês e Espanhol ficaram misturados pelo 02_junta_idiomas.py
FORA={"P9659-Q046-ING","P9659-Q047-ING","P9659-Q048-ING","P9661-Q046-ING","P9661-Q047-ING","P9661-Q048-ING","P9661-Q049-ING","P9661-Q050-ING","P9663-Q046-ING","P9663-Q047-ING",
      "P9665-Q046-ING","P9665-Q047-ING","P9667-Q046-ING","P9667-Q047-ING","P9667-Q048-ING","P9667-Q049-ING"}
for o in sorted(FORA): U.fora(L,o,"idioma: o texto-base e/ou as alternativas desta questão de Inglês estão misturados com os de Espanhol (ou o texto-base inglês não está ligado); precisa ser refeito lendo as páginas do idioma; fora até lá")
for o in ("P9665-Q049-ESP","P9665-Q050-ESP"):
    U.fora(L,o,"idioma: alternativas em português de outra questão coladas na alternativa E (Q49) / alternativas fora do padrão e sem gabarito lido (Q50); precisa ser refeita lendo as páginas do idioma; fora até lá")
