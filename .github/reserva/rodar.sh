#!/usr/bin/env bash
# Tenta os modelos gratuitos do OpenCode até um deles alterar o projeto.
set -uo pipefail
BASE=$(git rev-parse HEAD)
echo "$BASE" > "$RUNNER_TEMP/base.txt"
PEDIDO="Leia AGENTS.md e HANDOFF.md e continue exatamente a tarefa descrita em HANDOFF.md, sem recomeçar e sem apagar funcionalidades. Não edite a pasta .github. Ao terminar, atualize o HANDOFF.md."
MODELOS="opencode/deepseek-v4.1-flash-free $(opencode models opencode | grep -- '-free$' | grep -v deepseek-v4.1-flash | head -5)"
for M in $MODELOS; do
  echo "== Tentando $M"
  timeout 1500 opencode run -m "$M" "$PEDIDO"
  CODIGO=$?
  git add -A -- . ':!.github'
  # compara com o commit inicial: vale mesmo se o agente tiver feito commits
  if ! git diff --cached --quiet "$BASE" -- . ':!.github' ':!HANDOFF.md'; then
    echo "$M (saída $CODIGO)" > "$RUNNER_TEMP/modelo.txt"
    exit 0
  fi
  echo "$M não alterou nada (saída $CODIGO)"
done
echo "Nenhum modelo gratuito conseguiu trabalhar."
exit 1
