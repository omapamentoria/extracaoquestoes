def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
# ---- P13667 (Medicina 2025.1 dia 2) -- páginas sem divisão em colunas (NAO_DIVIDE)
raw("P13667-Q001","título 'Tecnologias' (cabeçalho de seção) tirado do começo do enunciado; filogenia conferida no recorte. O registro antigo parecido (8084) tem as alternativas em OUTRA ordem: não casar",statement_sub=[[r"\A\*\*\*Tecnologias\*\*\*\n\n",""]])
ok("P13667-Q009",motivo="conferido; 'pano-branco' é palavra composta")
ok("P13667-Q012",motivo="ciclo da Ascaris conferido no recorte; 'Fonte' é o crédito")
ok("P13667-Q018",motivo="equação do equilíbrio (imagem) e dados conferidos no recorte")
ok("P13667-Q020",motivo="equilíbrio do PbI2 (imagem) e alternativas conferidos no recorte")
full(L,"P13667-Q034","Elásticos extensores têm sido cada vez mais utilizados em atividades físicas que envolvem grupos musculares específicos do corpo humano (ver figura a seguir). Certo elástico extensor possui constante elástica de 50,0 N/m e comprimento relaxado (não esticado) de 30,0 cm. Uma pessoa estica esse elástico desde a situação relaxada até o comprimento de 50,0 cm. Considerando que a força elástica obedeça à lei de Hooke, qual foi o trabalho realizado pela força elástica nesse processo?\n\n{{img:1}}\n\nFonte: www.useepulari.com.br/blog/exercicios-com-elastico-confira-os-melhores-movimentos-para-fazer-com-o-acessorio",
     alts=["−2,00 J","−1,00 J","0 J","1,00 J","2,00 J"],
     motivo="as alternativas estão em duas colunas (A–C à esquerda, D–E à direita) e saíram misturadas (só 3 alternativas, com 'E)' dentro da A e 'D)' solto no enunciado): relidas no recorte e separadas")
full(L,"P13667-Q035","A figura mostra uma corda tensionada na horizontal onde há uma onda senoidal estacionária. Os nós da onda estacionária estão bem definidos. Sabendo-se que a frequência de oscilação da corda vale f = 3,0 Hz, calcule a velocidade de propagação de ondas nesta corda e nesta condição de tensionamento.\n\n{{img:1}}",
     alts=["2,0 m/s","3,0 m/s","4,0 m/s","5,0 m/s","6,0 m/s"],
     motivo="as alternativas (duas colunas: A–C e D–E) não tinham sido extraídas e a figura estava antes do enunciado: alternativas lidas no recorte, figura colocada depois do texto")
ok("P13667-Q040",motivo="solenoide conferido no recorte; 'Fonte' é o crédito; μ0 = 4π×10⁻⁷ N/A² e π = 3,000 conferidos")
_c=_carrega(L); _c.setdefault("_nao_casa",{}).update({"P13667-Q001":[8084]}); _grava(L,_c)
