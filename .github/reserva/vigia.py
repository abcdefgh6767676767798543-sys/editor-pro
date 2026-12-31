"""Decide se a IA reserva deve assumir. Usa só o HANDOFF.md e o git."""
import datetime, re, subprocess, sys

LIMITE_HORAS = 2


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True)


def campo(texto, nome):
    m = re.search(rf"^{nome}:[ \t]*(.*)$", texto, re.M)
    return m.group(1).strip() if m else ""


def decidir(texto, agora, ultimo_commit, branches_pendentes, forcar):
    if branches_pendentes:
        return False, "trava: trabalho da reserva ainda não incorporado: " + ", ".join(branches_pendentes)
    if forcar:
        return True, "acionada manualmente"
    estado = campo(texto, "estado")
    if estado == "passar":
        return True, "o Claude ou a pessoa pediu a passagem"
    if estado != "claude":
        return False, f"nada a fazer (estado: {estado or 'vazio'})"
    try:
        sinal = datetime.datetime.fromisoformat(campo(texto, "atualizado").replace("Z", "+00:00"))
        horas = (agora - max(sinal, ultimo_commit)).total_seconds() / 3600
    except (ValueError, TypeError):
        return False, "campo 'atualizado' inválido"
    if horas >= LIMITE_HORAS:
        return True, f"tarefa aberta e sem sinal há {horas:.1f} h"
    return False, f"Claude ainda ativo (último sinal há {horas:.1f} h)"


def main():
    forcar = "--forcar" in sys.argv
    refs = git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/reserva").stdout.split()
    pendentes = [r for r in refs if git("merge-base", "--is-ancestor", r, "HEAD").returncode != 0]
    ultimo = datetime.datetime.fromisoformat(git("log", "-1", "--format=%cI").stdout.strip())
    with open("HANDOFF.md", encoding="utf-8") as f:
        texto = f.read()
    sim, motivo = decidir(texto, datetime.datetime.now(datetime.timezone.utc), ultimo, pendentes, forcar)
    print(f"assumir={'sim' if sim else 'nao'}")
    print(f"motivo={motivo}")


if __name__ == "__main__":
    main()
