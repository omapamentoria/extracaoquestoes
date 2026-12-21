# FPS 2027.1 (P13713 Medicina d1, P13715 Medicina d2, P13717 Grupo 1 d2)
def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
full(L,"P13713-Q005","Uma empresa de purificação de água cobra uma fatura mensal P, em reais, baseada no volume V, em metros cúbicos, de acordo com o seguinte regime aditivo progressivo:\n\n**Faixa I:** volume de até 8 m³, valor fixo de R$ 160,00;  \n**Faixa II:** volume superior a 8 m³ e até 16 m³, acrescenta-se uma tarifa de R$ 20,00 por metro cúbico excedente a 8 m³; **Faixa III:** volume superior a 16 m³ e até 24 m³, acrescenta-se uma tarifa de R$ 40,00 por metro cúbico excedente a 16 m³.\n\nConsiderando esse regime de cobrança, qual dentre os gráficos abaixo representa o valor P, em reais, a ser pago por mês em função do volume V, em metros cúbicos, de água ultrapurificada, consumido por uma unidade hospitalar cuja capacidade máxima de consumo é de 24 m³ por mês?",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4,5],extra=[FG+"P13713_Q005_%s.png"%x for x in "ABCDE"],
     motivo="os 5 gráficos estavam soltos e desordenados (3 alternativas só): cada gráfico recortado da página 3 (sem a letra) e posto na sua alternativa")
ok("P13713-Q007",motivo="tabela dos tempos de espera (Quinta-feira = x) conferida na página")
ok("P13713-Q040",motivo="foto da morfoescultura conferida; 'Fonte' é o crédito")
full(L,"P13715-Q001","O sistema sanguíneo ABO e o fator Rh foram descobertos pelo médico austríaco Karl Landsteiner, respectivamente, nos anos de 1901 e 1940. O conhecimento desses tipos sanguíneos é fundamental para garantir a segurança em transfusões de sangue e evitar reações imunológicas graves que podem levar à morte.\n\nDurante o acompanhamento gestacional, o conhecimento do fator Rh da mãe e do filho também é essencial para prevenir a Doença Hemolítica do Recém-Nascido (eritroblastose fetal).\n\nSobre esse tema, analise o heredograma a seguir, no qual estão destacados os grupos sanguíneos ABO e Rh de alguns membros de uma família.\n\n{{img:1}}\n\nConsidere as possibilidades de tipos sanguíneos para o grupo ABO de PEDRO, bem como a sua chance de apresentar ou não apresentar eritroblastose fetal (EF), e assinale a alternativa correta.",
     alts=["Possíveis tipos sanguíneos de Pedro: grupo AB ou O; chance de EF: sim","Possíveis tipos sanguíneos de Pedro: grupo A ou B; chance de EF: não","Possíveis tipos sanguíneos de Pedro: grupos A, B ou AB; chance de EF: sim","Possíveis tipos sanguíneos de Pedro: grupo AB, O; chance de EF: não","Possíveis tipos sanguíneos de Pedro: grupo A ou B; chance de EF: sim"],remove=[2,3,4,5],
     motivo="as alternativas são as linhas de um quadro (colunas 'Possíveis tipos sanguíneos de Pedro' e 'Chance de EF'); só a A tinha sido lida e B a E eram imagens soltas: as 5 linhas transcritas da página 9")
ok("P13717-Q024",motivo="conferida na página; o hífen de 'teia-de-fada' é do texto")
full(L,"P13717-Q049","Uma escola realizou uma campanha de arrecadação de materiais recicláveis. Ao final do projeto, a quantidade de material arrecadada foi resumida na tabela a seguir:\n\n{{img:1}}\n\nAssinale a única alternativa cujo gráfico representa corretamente a distribuição percentual das quantidades de materiais recicláveis arrecadados pela escola.",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[2,3,4,5,6],extra=[FG+"P13717_Q049_%s.png"%x for x in "ABCDE"],
     motivo="os 5 gráficos estavam soltos e desordenados (3 alternativas só): cada gráfico recortado da página 20 (sem a letra) e posto na sua alternativa; a tabela de materiais foi mantida")
ok("P13717-Q050",motivo="tabela dos passos diários conferida na página")
# ---- correções lidas na página (2027.1)
raw("P13715-Q005","frase cortada em dois parágrafos ('tropical, / vias'): emendada",statement_sub=[[r"clima tropical,\s*\n\nvias","clima tropical, vias"]])
full(L,"P13715-Q022","O equilíbrio de eletrólitos no organismo é essencial para processos como transmissão de impulsos nervosos, contração muscular e manutenção do volume dos líquidos corporais. Entre os íons biologicamente relevantes, estão Na⁺, K⁺, Mg²⁺ e Ca²⁺. Alterações significativas em suas concentrações sanguíneas podem comprometer o funcionamento de diferentes órgãos. Considere a representação ao lado de um recorte da tabela periódica mostrando a posição desses elementos. Sobre as propriedades periódicas de seus átomos e íons, assinale a afirmativa correta.\n\n{{img:1}}",
     motivo="o texto estava cortado ao meio pela figura (que na página fica ao lado do enunciado): frase emendada e figura posta depois do enunciado")
raw("P13715-Q031","expoentes (10³, 10², 10⁴) tinham saído como '103', '102', '104': corrigidos como na página 18",
    statement_sub=[[r"2,4 × 103 J/g","2,4 × 10<sup>3</sup> J/g"]],
    alternativas={"A":"2,4 × 10<sup>2</sup> W","B":"1,2 × 10<sup>2</sup> W","C":"1,4 × 10<sup>4</sup> W","D":"4,8 × 10<sup>2</sup> W","E":"2,4 × 10<sup>3</sup> W"})
raw("P13715-Q032","expoente de 1,0 × 10⁵ Pa tinha saído como '105': corrigido",statement_sub=[[r"1,0 × 105 Pa","1,0 × 10<sup>5</sup> Pa"]])
raw("P13715-Q033","expoente de 1 MHz = 10⁶ Hz tinha saído como '106': corrigido",statement_sub=[[r"1 MHz = 106 Hz","1 MHz = 10<sup>6</sup> Hz"]])
raw("P13715-Q034","expoentes das alternativas A, B, D e E (10⁷ e 10¹⁰ V/m) tinham saído como '107', '1010': corrigidos",
    alternativas={"A":"1,0 × 10<sup>7</sup> V/m, com sentido ↑","B":"1,0 × 10<sup>10</sup> V/m, com sentido ↓","C":None,"D":"1,0 × 10<sup>7</sup> V/m, com sentido ↓","E":"1,0 × 10<sup>10</sup> V/m, com sentido ↑"})
raw("P13717-Q043","a fração 14/15 tinha ido parar no meio da frase ('No / 14/15 / Grupo 1'): frase refeita como na página 19",
    statement_sub=[[r"No\s*\n\n\\\(\\frac\{14\}\{15\}\\\)\s*\n\nGrupo 1, composto por 60 pacientes, constatou-se que deles apresentaram","No Grupo 1, composto por 60 pacientes, constatou-se que \\(\\frac{14}{15}\\) deles apresentaram"],[r"No Grupo 2,\s*\n\ncomposto","No Grupo 2, composto"]])
raw("P13717-Q045","potências de 10 ('10⁶ m²' e '10⁵ m²') tinham saído como '106' e '105': corrigidas",
    statement_sub=[[r"representa 106 metros","representa 10<sup>6</sup> metros"],[r"para cada 105 metros","para cada 10<sup>5</sup> metros"]])
