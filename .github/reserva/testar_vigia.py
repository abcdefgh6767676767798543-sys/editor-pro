import datetime as dt
from vigia import decidir

agora = dt.datetime(2027, 1, 1, 12, tzinfo=dt.timezone.utc)
velho = agora - dt.timedelta(hours=5)


def doc(estado, horas):
    t = (agora - dt.timedelta(hours=horas)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return f"estado: {estado}\natualizado: {t}\n"


casos = [
    ("livre não dispara", doc("livre", 9), velho, [], False, False),
    ("claude ativo não dispara", doc("claude", 1), velho, [], False, False),
    ("commit recente não dispara", doc("claude", 9), agora, [], False, False),
    ("claude parado dispara", doc("claude", 3), velho, [], False, True),
    ("passar dispara", doc("passar", 0), agora, [], False, True),
    ("manual dispara", doc("livre", 0), agora, [], True, True),
    ("trava vence tudo", doc("passar", 9), velho, ["origin/reserva/1"], True, False),
    ("data inválida não dispara", "estado: claude\natualizado: ontem\n", velho, [], False, False),
]
for nome, texto, commit, pend, forcar, esperado in casos:
    assert decidir(texto, agora, commit, pend, forcar)[0] is esperado, nome
    print("OK", nome)
