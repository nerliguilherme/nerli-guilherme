# Tópicos na linha do tempo final (p1 + p2 + p3 = 87,5 s)
P1, P2 = 37.801, 28.333
CHAPTERS = [  # (início, fim, número, título)
    (0.0, 7.0, 1, "Teoria"),
    (7.0, 12.0, 2, "EPI"),
    (12.0, 29.0, 3, "Subida no andaime"),
    (29.0, P1 + P2, 4, "Resgate"),
    (P1 + P2, 79.0, 5, "Nós e cordas"),
    (79.0, 87.5, 0, "Equipe Ngraph"),
]
SUBS = [  # (início, fim, texto)
    (0.4, 6.6, "Riscos do trabalho acima de 2 metros"),
    (7.3, 11.8, "Cinto paraquedista, capacete e luvas"),
    (12.3, 19.5, "Talabarte preso na ancoragem"),
    (20.0, 28.6, "Subida com 3 pontos de apoio"),
    (29.3, 37.5, "Resgate da vítima no andaime"),
    (P1 + 0.3, P1 + 3.0, "Retirada do cinto"),
    (P1 + 3.3, P1 + 21.5, "Avaliar consciência e respiração"),
    (P1 + 21.8, P1 + P2 - 0.3, "Movimentar a vítima com cuidado"),
    (P1 + P2 + 0.3, P1 + P2 + 7.8, "Nós para içar material"),
    (P1 + P2 + 8.0, 78.7, "Teste do nó antes do peso"),
    (79.3, 87.2, "Segurança é responsabilidade de todos"),
]
