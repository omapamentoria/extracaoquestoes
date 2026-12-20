def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13647 (FPS Outros Cursos 2022.2 - Grupo I; 50 questões, sem Espanhol)
full(L,"P13647-Q005","**TEXTO 5**\n\n{{imgx:1}}\n\nDisponível em: http://adusb.org.br/web/page?slug=news&id=9737&pslug=#.YoP4kKjMLIU. Acesso em 17/05/22.\n\nO **Texto 5** informa ao leitor, explicitamente, que:",
     extra=[FG+"P13647_Q005_grafico.png"],motivo="o gráfico de barras do Texto 5 (salário do professor) não tinha sido extraído e o endereço estava partido: gráfico recortado da página 4 e texto-base refeito")
ok("P13647-Q015",motivo="capa da Newsweek conferida; 'Disponível em' é o crédito")
ok("P13647-Q016",motivo="charge conferida; 'Disponível em' é o crédito")
ok("P13647-Q017",motivo="gráfico 'Employment Outlook' conferido; 'Disponível em' é o crédito")
ok("P13647-Q021",motivo="foto do Túnel Cascavel conferida; a faixa 'Questões de 21 a 42' que estava grudada como texto-base foi tirada")
raw("P13647-Q023","as 5 figuras (A a E, caixas com legenda) estavam fora de ordem: a figura A tinha ido para o começo do enunciado e a alternativa A ficou vazia; A–E refeitas na ordem da página",
    statement_sub=[[r"\A\{\{img:1\}\}\n\n",""]],alternativas={"A":"{{img:1}}"})
raw("P13647-Q025","a barra '/' das alternativas saía em negrito ('288**/**300'): arrumada",alternativas={"A":"288/300","B":"27,0/15,0","C":"1,00","D":"300/288","E":"15,0/27,0"})
ok("P13647-Q032",motivo="conferido na página; 'espalharem-se' é hífen da própria palavra")
raw("P13647-Q035","'sagui-de- Schneider' (espaço depois do hífen de fim de linha) arrumado nas alternativas A e E",alt_sub={"A":[r"sagui-de- Schneider","sagui-de-Schneider"],"E":[r"sagui-de- Schneider","sagui-de-Schneider"]})
full(L,"P13647-Q040","As verminoses são doenças associadas à má higiene, que causam dores abdominais, náuseas, diarreia, perda de peso, dentre outros sintomas, e acometem indivíduos de todas as classes sociais.\n\n{{imgx:1}}\n\nConsiderando a lombriga (A), o ancilostoma (B) e a filária (C), são observadas características em comum, tais como:",
     remove=[1],extra=[FG+"P13647_Q040_fotos.png"],motivo="as três fotos tinham perdido os números 1), 2), 3): recortadas da página 13 junto com os números")
raw("P13647-Q042","a faixa 'MATEMÁTICA E SUAS TECNOLOGIAS / Questões de 43 a 50' (imagem de cabeçalho) tinha entrado depois da alternativa E: tirada",remove_imagens=[1],alt_sub={"E":[r"\s*\{\{img:1\}\}\s*$",""]})
ok("P13647-Q043",motivo="tabela das espécies conferida na página; a faixa 'Questões de 43 a 50' que estava como texto-base foi tirada")
full(L,"P13647-Q048","Recentemente, pedi a quatro membros da minha classe para desenharem gráficos de barras de alguns dados que coletamos. Cada aluno produziu um gráfico de barras, mas cada um deles desenhou exatamente duas barras com a altura errada em seu gráfico. Nas alternativas a seguir estão os gráficos produzidos pelos alunos e o gráfico correto. Qual gráfico representa corretamente os dados coletados? (Todos os gráficos estão produzidos na mesma escala.)",
     alts=["{{imgx:%d}}"%k for k in range(1,6)],remove=[1,2,3,4],extra=[FG+"P13647_Q048_%s.png"%x for x in "ABCDE"],
     motivo="só 4 dos 5 gráficos tinham sido extraídos (o D faltava): os 5 recortados um a um da página 14, na ordem A–E")
