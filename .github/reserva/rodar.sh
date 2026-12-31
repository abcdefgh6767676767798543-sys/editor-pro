#!/usr/bin/env bash
# Tenta os modelos gratuitos do OpenCode até um deles alterar o projeto.
set -uo pipefail
PEDIDO="Leia AGENTS.md e HANDOFF.md e continue exatamente a tarefa descrita em HANDOFF.md, sem recomeçar e sem apagar funcionalidades. Não edite a pasta .github. Ao terminar, atualize o HANDOFF.md."
MODELOS="opencode/deepseek-v4.1-flash-free $(opencode models opencode | grep -- '-free$' | grep -v deepseek-v4.1-flash | head -5)"
for M in $MODELOS; do
  echo "== Tentando $M"
  timeout 1500 opencode run -m "$M" "$PEDIDO"
  CODIGO=$?
  if [ -n "$(git status --porcelain -- . ':!.github')" ]; then
    echo "$M (saída $CODIGO)" > "$RUNNER_TEMP/modelo.txt"
    exit 0
  fi
  echo "$M não alterou nada (saída $CODIGO)"
done
echo "Nenhum modelo gratuito conseguiu trabalhar."
exit 1
