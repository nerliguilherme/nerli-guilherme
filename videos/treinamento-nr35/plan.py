# Roteiro de edição do treinamento NR 35
# (fonte, início, fim, capítulo, [(tempo relativo, legenda)])
CH = {1: "Teoria", 2: "EPI", 3: "Subida no andaime", 4: "Resgate", 5: "Nós e cordas"}
SEGS = [
    ("a", 0.0, 6.8, 1, [(0, "Trabalho em altura é toda atividade acima de <b>2 metros</b> do chão com risco de queda.")]),
    ("a", 8.0, 11.0, 1, [(0, "Antes de subir, <b>todo colaborador</b> precisa ser treinado.")]),
    ("a", 11.0, 15.8, 2, [(0, "Cinto paraquedista <b>bem ajustado</b>, capacete com jugular e luvas. Confira tudo antes de usar.")]),
    ("a", 16.0, 25.5, 3, [(0, "Andaime <b>montado, travado</b> e com guarda-corpo."),
                          (4.7, "Talabarte <b>sempre preso</b> a um ponto de ancoragem.")]),
    ("b", 0.0, 7.0, 3, [(0, "Suba com calma, usando <b>3 pontos de apoio</b>."),
                        (3.5, "O instrutor acompanha e <b>corrige</b> de baixo.")]),
    ("b", 7.0, 13.6, 4, [(0, "<b>Plano de resgate:</b> a equipe precisa saber tirar o colega do alto."),
                         (3.4, "Desça a vítima com o apoio de <b>toda a equipe</b>.")]),
    ("b", 14.0, 18.5, 4, [(0, "Retire o cinto com cuidado, <b>sem movimentos bruscos</b>.")]),
    ("b", 19.0, 37.5, 4, [(0, "Mantenha a calma e avalie: a vítima está <b>consciente</b>? <b>Respira</b>?"),
                          (6.2, "Afrouxe o cinto e deixe a vítima <b>confortável</b>."),
                          (12.4, "Chame socorro: <b>SAMU 192</b> · <b>Bombeiros 193</b>.")]),
    ("c", 0.0, 6.8, 4, [(0, "Movimente a vítima <b>devagar</b> e sempre com ajuda.")]),
    ("c", 7.0, 18.8, 5, [(0, "Nós e cordas certos para <b>içar material</b> e ancorar com segurança."),
                         (6.0, "<b>Teste o nó</b> antes de colocar peso.")]),
    ("c", 21.5, 25.5, 0, [(0, "Segurança é <b>responsabilidade de todos</b>.")]),
]
INTRO = 3.5
OUTRO = 3.5
